(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.PromptCaptureSound=api;})(typeof globalThis!=='undefined'?globalThis:this,function(){
  const SAMPLE_RATE=48000;
  const styles={
    soft:{length:.065,body:310,tone:1450,noise:.24,bodyGain:.75,decay:.009,release:.016},
    laptop:{length:.045,body:610,tone:2650,noise:.54,bodyGain:.38,decay:.005,release:.011},
    mechanical:{length:.085,body:210,tone:3350,noise:.64,bodyGain:.72,decay:.012,release:.024}
  };
  function sample(event,settings,seed=44,sampleRate=SAMPLE_RATE){
    const p=styles[settings.style]||styles.soft;
    let rng=(seed+Math.imul((event.index||0)+1,2654435761))>>>0;
    const random=()=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng/4294967296;};
    const special=event.kind!=='key'||/\s/.test(event.key||'');
    const pitch=(.91+random()*.18)*(special?.73:1), gain=(.87+random()*.16)*(special?1.1:1);
    const out=new Float32Array(Math.ceil(p.length*sampleRate));let filtered=0;
    for(let i=0;i<out.length;i++){
      const t=i/sampleRate,noise=random()*2-1;
      filtered+=.3*(noise-filtered);
      const attack=Math.min(1,t/.0004), env=Math.exp(-t/p.decay);
      const body=Math.sin(2*Math.PI*p.body*pitch*t)*Math.exp(-t/.014)*p.bodyGain;
      const tick=(noise-filtered)*p.noise+Math.sin(2*Math.PI*p.tone*pitch*t)*.17;
      const r=t-p.release;
      const release=r>0?(noise-filtered)*.18*Math.min(1,r/.0003)*Math.exp(-r/.004):0;
      out[i]=.38*gain*(attack*(body+tick*env)+release)*Math.min(1,(p.length-t)/.004);
    }
    return out;
  }
  function markers(timeline,{fps,durationMs=timeline.duration}={}){
    if(!timeline.config.audio.enabled||timeline.config.audio.volume===0)return [];
    const last=fps?Math.max(0,durationMs-1000/fps):durationMs;
    return timeline.sounds.filter(e=>e.at<=durationMs+1e-6&&(timeline.config.audio.actions||!['accept','submit'].includes(e.kind))).map(e=>({...e,at:fps?Math.min(last,Math.ceil(e.at*fps/1000-1e-9)*1000/fps):e.at}));
  }
  function render(timeline,{durationMs=timeline.duration,fps,sampleRate=SAMPLE_RATE}={}){
    if(durationMs>180001)throw Error('Typing sound supports takes up to 180 seconds.');
    const pcm=new Float32Array(Math.max(1,Math.round(durationMs*sampleRate/1000)));
    for(const event of markers(timeline,{fps,durationMs})){
      const click=sample(event,timeline.config.audio,timeline.config.timing.seed,sampleRate),start=Math.round(event.at*sampleRate/1000);
      for(let i=0;i<click.length&&start+i<pcm.length;i++)pcm[start+i]+=click[i]*timeline.config.audio.volume;
    }
    // A fixed soft limiter keeps dense or simultaneous keystrokes below clipping.
    const fade=Math.round(.004*sampleRate);
    for(let i=0;i<pcm.length;i++)pcm[i]=Math.tanh(pcm[i])*.88*Math.min(1,(pcm.length-1-i)/fade);
    return pcm;
  }
  function wav(pcm,sampleRate=SAMPLE_RATE){
    const buffer=new ArrayBuffer(44+pcm.length*2),v=new DataView(buffer);
    const str=(offset,s)=>{for(let i=0;i<s.length;i++)v.setUint8(offset+i,s.charCodeAt(i));};
    str(0,'RIFF');v.setUint32(4,buffer.byteLength-8,true);str(8,'WAVE');str(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,sampleRate,true);v.setUint32(28,sampleRate*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);str(36,'data');v.setUint32(40,pcm.length*2,true);
    for(let i=0;i<pcm.length;i++)v.setInt16(44+i*2,Math.round(Math.max(-1,Math.min(1,pcm[i]))*32767),true);
    return new Uint8Array(buffer);
  }
  function createPlayer(){
    let context,serial=0,tapIndex=0,active=false;
    const sources=new Set(),cache=new WeakMap();
    async function ready(){const Constructor=globalThis.AudioContext||globalThis.webkitAudioContext;if(!Constructor)throw Error('Audio playback is unavailable in this browser.');if(!context)context=new Constructor({sampleRate:SAMPLE_RATE});if(context.state==='suspended')await context.resume();if(context.state!=='running')throw Error('Click Play to enable browser audio.');return context;}
    function stop(){serial++;active=false;for(const node of sources){try{node.stop();}catch{}node.disconnect();}sources.clear();}
    function source(pcm,at,offset=0){const buffer=context.createBuffer(1,pcm.length,SAMPLE_RATE);buffer.copyToChannel(pcm,0);const node=context.createBufferSource();node.buffer=buffer;node.connect(context.destination);sources.add(node);node.onended=()=>{sources.delete(node);if(!sources.size)active=false;node.disconnect();};node.start(at,offset);return node;}
    async function play(timeline,position=0){
      stop();if(!timeline.config.audio.enabled||timeline.config.audio.volume===0)return null;
      const id=serial;await ready();if(id!==serial)return null;
      let pcm=cache.get(timeline);if(!pcm){pcm=render(timeline);cache.set(timeline,pcm);}
      const startsAt=context.currentTime+.025;
      source(pcm,startsAt,Math.min(position/1000,(pcm.length-1)/SAMPLE_RATE));active=true;
      return ()=>Math.max(position,position+(context.currentTime-startsAt)*1000);
    }
    async function tap(settings,kind='key',key=''){
      if(!settings.enabled||!settings.volume||(!settings.actions&&['accept','submit'].includes(kind)))return;
      const id=serial;await ready();if(id!==serial)return;
      const pcm=sample({kind,key,index:tapIndex++},settings);
      for(let i=0;i<pcm.length;i++)pcm[i]=Math.tanh(pcm[i]*settings.volume)*.88;
      source(pcm,context.currentTime);
    }
    return {play,stop,tap,status:()=>({state:context?.state||'idle',playing:active,sources:sources.size})};
  }
  return {SAMPLE_RATE,styles,sample,markers,render,wav,createPlayer};
});
