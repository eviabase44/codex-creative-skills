// Inline gifenc.js first. These encoders use only the supplied canvases.
// No networking, storage, audio track, encoder worker, or external runtime.
;(function () {
  'use strict'
  const pause = () => new Promise(resolve => setTimeout(resolve, 0))
  const ascii = text => new TextEncoder().encode(text)
  function frameCount(seconds, fps) {
    if (!Number.isFinite(seconds) || seconds <= 0) throw Error('Choose a positive duration.')
    return Math.max(1, Math.round(seconds * fps))
  }

  // A PDF with one JPEG XObject per page. Blob sizes, not JS string lengths,
  // determine byte offsets and stream lengths. The page box preserves the 4:5 art.
  async function pdf(pages) {
    if (!pages.length) throw Error('Add a slide before exporting.')
    const parts = [], offsets = [0]
    let size = 0
    function append(item) {
      const part = typeof item === 'string' ? ascii(item) : item
      parts.push(part)
      size += part instanceof Blob ? part.size : part.byteLength
    }
    function object(id, dictionary, stream) {
      offsets[id] = size
      append(id + ' 0 obj\n<< ' + dictionary)
      if (stream) {
        append(' /Length ' + stream.size + ' >>\nstream\n')
        append(stream)
        append('\nendstream')
      } else {
        append(' >>')
      }
      append('\nendobj\n')
    }
    append('%PDF-1.4\n%')
    append(new Uint8Array([226, 227, 207, 211, 10]))
    object(1, '/Type /Catalog /Pages 2 0 R')
    const pageIds = Array.from(pages, (_, i) => (3 + 3 * i) + ' 0 R')
    object(2, '/Type /Pages /Count ' + pageIds.length + ' /Kids [' + pageIds.join(' ') + ']')
    for (let i = 0; i < pages.length; i++) {
      const canvas = pages[i], id = 3 + 3 * i
      const { width, height } = canvas
      const jpg = await new Promise(resolve => canvas.toBlob(resolve, 'image/jpeg', 0.96))
      if (!jpg || jpg.type !== 'image/jpeg') throw Error('Could not encode slide ' + (i + 1) + ' as JPEG.')
      object(id, '/Type /Page /Parent 2 0 R /MediaBox [0 0 ' + width + ' ' + height +
        '] /Resources << /XObject << /Im ' + (id + 1) + ' 0 R >> >> /Contents ' + (id + 2) + ' 0 R')
      object(id + 1, '/Type /XObject /Subtype /Image /Width ' + width + ' /Height ' + height +
        ' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode', jpg)
      object(id + 2, '', new Blob(['q\n' + width + ' 0 0 ' + height + ' 0 0 cm\n/Im Do\nQ\n']))
    }
    const xref = size
    append('xref\n0 ' + offsets.length + '\n0000000000 65535 f \n')
    for (const offset of offsets.slice(1)) append(String(offset).padStart(10, '0') + ' 00000 n \n')
    append('trailer\n<< /Size ' + offsets.length + ' /Root 1 0 R >>\nstartxref\n' + xref + '\n%%EOF\n')
    return new Blob(parts, { type: 'application/pdf' })
  }

  async function gif(draw, seconds, progress = () => {}) {
    if (!globalThis.storyGifenc) throw Error('The offline GIF encoder is missing.')
    const { GIFEncoder, quantize, applyPalette } = globalThis.storyGifenc
    const encoder = GIFEncoder({ initialCapacity: 1024 * 1024 })
    const count = frameCount(seconds, 12)
    // Round cumulative times to GIF centiseconds to avoid drift.
    const tick = i => Math.round(i * seconds * 100 / count)
    progress(0)
    for (let i = 0; i < count; i++) {
      const frame = draw(seconds * i / count)
      const { width, height } = frame
      if (width !== 600 || height !== 750) throw Error('The GIF canvas must be 600 × 750.')
      const rgba = frame.getContext('2d').getImageData(0, 0, width, height).data
      // Bound palette clustering cost for photographic and textured backgrounds.
      const palette = quantize(rgba, 256, { format: 'rgb444' })
      const indexed = applyPalette(rgba, palette)
      encoder.writeFrame(indexed, width, height, {
        palette, repeat: 0, delay: 10 * Math.max(1, tick(i + 1) - tick(i)),
      })
      if ((i + 1) % 2 === 0 && i + 1 < count) {
        progress((i + 1) / count)
        await pause()
      }
    }
    encoder.finish()
    const blob = new Blob([encoder.bytesView()], { type: 'image/gif' })
    progress(1)
    return blob
  }

  // Single-track ISO BMFF. Baseline AVC has no B frames, so presentation and
  // decode times coincide. All samples occupy one chunk. Only the metadata
  // is assembled in memory twice to place moov ahead of mdat for fast start.
  const zeros = n => new Uint8Array(n)
  const u16 = n => new Uint8Array([n >>> 8, n])
  const u32 = n => new Uint8Array([n >>> 24, n >>> 16, n >>> 8, n])
  function join(parts) {
    const out = zeros(parts.reduce((n, part) => n + part.length, 0))
    let pos = 0
    for (const part of parts) { out.set(part, pos); pos += part.length }
    return out
  }
  function box(type, ...parts) {
    const size = 8 + parts.reduce((n, part) => n + part.length, 0)
    return join([u32(size), ascii(type), ...parts])
  }
  const full = (type, flags, ...parts) => box(type, u32(flags), ...parts)
  const scale = 30000
  function mux(width, height, avcC, samples, durations, sync) {
    const duration = durations.reduce((a, b) => a + b, 0)
    const dataSize = samples.reduce((n, s) => n + s.length, 0)
    const ftyp = box('ftyp', ascii('isom'), u32(512), ascii('isomiso2avc1mp41'))
    const matrix = join([u32(65536), zeros(12), u32(65536), zeros(12), u32(1 << 30)])
    const mvhd = full('mvhd', 0, zeros(8), u32(scale), u32(duration), u32(65536),
      u16(256), zeros(10), matrix, zeros(24), u32(2))
    const tkhd = full('tkhd', 7, zeros(8), u32(1), zeros(4), u32(duration), zeros(16),
      matrix, u32(width * 65536), u32(height * 65536))
    const mdhd = full('mdhd', 0, zeros(8), u32(scale), u32(duration), u16(0x55c4), zeros(2))
    const hdlr = full('hdlr', 0, zeros(4), ascii('vide'), zeros(12), ascii('VideoHandler\0'))
    const vmhd = full('vmhd', 1, zeros(8))
    const dinf = box('dinf', full('dref', 0, u32(1), full('url ', 1)))
    const avc1 = box('avc1', zeros(6), u16(1), zeros(16), u16(width), u16(height),
      u32(72 * 65536), u32(72 * 65536), zeros(4), u16(1), zeros(32), u16(24),
      u16(65535), box('avcC', avcC))
    const stsd = full('stsd', 0, u32(1), avc1)
    const runs = []
    for (const dt of durations) {
      const last = runs[runs.length - 1]
      if (last && last.dt === dt) last.count++
      else runs.push({ dt, count: 1 })
    }
    const stts = full('stts', 0, u32(runs.length), join(runs.flatMap(r => [u32(r.count), u32(r.dt)])))
    const stss = full('stss', 0, u32(sync.length), join(sync.map(u32)))
    const stsc = full('stsc', 0, u32(1), u32(1), u32(samples.length), u32(1))
    const stsz = full('stsz', 0, u32(0), u32(samples.length), join(samples.map(s => u32(s.length))))
    function movie(offset) {
      const stco = full('stco', 0, u32(1), u32(offset))
      const stbl = box('stbl', stsd, stts, stss, stsc, stsz, stco)
      const mdia = box('mdia', mdhd, hdlr, box('minf', vmhd, dinf, stbl))
      return box('moov', mvhd, box('trak', tkhd, mdia))
    }
    const offset = ftyp.length + movie(0).length + 8
    if (dataSize + offset > 0xffffffff || duration > 0xffffffff) throw Error('Shorten the video before export.')
    return new Blob([ftyp, movie(offset), u32(dataSize + 8), ascii('mdat'), ...samples], { type: 'video/mp4' })
  }

  async function mp4(draw, seconds, progress = () => {}) {
    const width = 1080, height = 1350, fps = 30
    const count = frameCount(seconds, fps)
    const tick = i => Math.round(i * seconds * scale / count)
    const us = i => Math.round(tick(i) * 1e6 / scale)
    if (typeof VideoEncoder === 'undefined' || typeof VideoFrame === 'undefined') {
      throw Error('Open the downloaded file in Chrome with WebCodecs enabled for MP4 export.')
    }
    const base = { width, height, framerate: fps, bitrate: 8000000, latencyMode: 'quality', avc: { format: 'avc' } }
    let config
    for (const codec of ['avc1.420028', 'avc1.42E028']) {
      const candidate = { ...base, codec }
      if ((await VideoEncoder.isConfigSupported(candidate)).supported) { config = candidate; break }
    }
    if (!config) throw Error('This browser cannot encode vertical H.264 video. Try Chrome on desktop.')
    let avcC, failure
    const samples = [], sync = [], durations = []
    const encoder = new VideoEncoder({
      error(error) { failure = error },
      output(chunk, meta) {
        const desc = meta?.decoderConfig?.description
        if (desc) {
          const next = ArrayBuffer.isView(desc)
            ? new Uint8Array(desc.buffer, desc.byteOffset, desc.byteLength).slice()
            : new Uint8Array(desc).slice()
          if (avcC && (avcC.length !== next.length || avcC.some((b, i) => b !== next[i]))) {
            failure = Error('H.264 settings changed during export.')
          }
          avcC = next
        }
        const i = samples.length
        if (Math.abs(chunk.timestamp - us(i)) > 1) failure = Error('H.264 frames arrived out of order.')
        const data = new Uint8Array(chunk.byteLength)
        chunk.copyTo(data)
        if (chunk.type === 'key') sync.push(i + 1)
        samples.push(data)
        durations.push(tick(i + 1) - tick(i))
      },
    })
    try {
      encoder.configure(config)
      progress(0)
      for (let i = 0; i < count; i++) {
        if (failure) throw failure
        const canvas = draw(seconds * i / count)
        if (canvas.width !== width || canvas.height !== height) throw Error('The MP4 canvas must be 1080 × 1350.')
        const frame = new VideoFrame(canvas, { timestamp: us(i), duration: us(i + 1) - us(i) })
        try { encoder.encode(frame, { keyFrame: i % (2 * fps) === 0 }) }
        finally { frame.close() }
        if (encoder.encodeQueueSize >= 8 || (i + 1) % 5 === 0) {
          progress(0.98 * (i + 1) / count)
          await pause()
          while (!failure && encoder.encodeQueueSize >= 8) await pause()
        }
      }
      if (failure) throw failure
      await encoder.flush()
      if (failure) throw failure
      if (!avcC?.length || samples.length !== count || sync[0] !== 1) throw Error('The H.264 export is incomplete.')
      const blob = mux(width, height, avcC, samples, durations, sync)
      progress(1)
      return blob
    } finally {
      if (encoder.state !== 'closed') encoder.close()
    }
  }

  globalThis.storyExports = Object.freeze({ pdf, gif, mp4 })
})();
