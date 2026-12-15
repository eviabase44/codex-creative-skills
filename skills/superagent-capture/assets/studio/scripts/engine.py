"""Copycat source-frame compositor. No live product actions or model calls."""
from pathlib import Path
from functools import lru_cache
import json,io,os,subprocess,hashlib,threading
import opening as opening_renderer
import mobile_ending as mobile_ending_renderer
from PIL import Image,ImageDraw,ImageFont
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
LIB=json.loads((ROOT/'library.json').read_text())
MODULES={m['id']:m for m in LIB['modules']}
FONT=os.environ.get('SUPERAGENT_FONT','/System/Library/Fonts/Supplemental/Arial.ttf')
BOLD=os.environ.get('SUPERAGENT_BOLD_FONT','/System/Library/Fonts/Supplemental/Arial Bold.ttf')
TRACKS={}
if (ROOT/'references/slots.json').exists():TRACKS=json.loads((ROOT/'references/slots.json').read_text())
SLOTS={s['id']:s for s in LIB['slots']}
LOCK=threading.Lock()

def validate(b):
 if not isinstance(b,dict) or b.get('product')!='base44-superagent':raise ValueError('This brief must target base44-superagent.')
 seq=b.get('sequence',[])
 if not isinstance(seq,list) or not 1<=len(seq)<=40 or any(x not in MODULES for x in seq):raise ValueError('Choose 1–40 captured modules.')
 if b.get('format','desktop') not in ['desktop','portrait','square']:raise ValueError('Unknown frame format.')
 if b.get('endingLayout','mobile_reflow') not in ['mobile_reflow','legacy_fit']:raise ValueError('Unknown ending layout.')
 if b.get('audio','silent') not in ['source','ending','silent']:raise ValueError('Unknown audio mode.')
 if b.get('framing','product') not in ['product','source']:raise ValueError('Unknown framing.')
 if b.get('kind','ugc') not in ['ugc','insert','prototype']:raise ValueError('Unknown project kind.')
 if not isinstance(b.get('content',{}),dict):raise ValueError('Content must be an object.')
 for key,value in b.get('content',{}).items():
  if key not in SLOTS:raise ValueError('Unknown content slot: '+key)
  if not isinstance(value,str) or len(value)>SLOTS[key].get('maxLength',300):raise ValueError('Content is too long: '+key)
 for flag in ['includeOpening','includeEnding','openingReducedMotion']:
  if flag in b and not isinstance(b[flag],bool):raise ValueError(flag+' must be a boolean.')
 if b.get('kind','ugc') in ['ugc','prototype'] and b.get('includeOpening',True) is False and b.get('openingOwner')!='parent':raise ValueError('A complete story needs the approved opening. Use openingOwner=parent only when the parent edit owns it.')
 if 'opening' in sequence(b):opening_renderer.check_content(b)
 return b

def sequence(b):
 out=list(b['sequence'])
 if b.get('includeOpening',b.get('kind','ugc') in ['ugc','prototype']) or 'opening' in out:out=['opening']+[x for x in out if x!='opening']
 if b.get('kind','ugc')=='ugc' and b.get('includeEnding',True):out=[x for x in out if x!='ending']+['ending']
 return out

def prepare(ids=None):
 if not (ROOT/'assets/source.mp4').is_file():
  raise ValueError('Missing original source. Run scripts/prepare-media.py in a project copy. See MEDIA.md.')
 for m in LIB['modules']:
  if ids is not None and m['id'] not in ids:continue
  if m['id']=='opening':continue
  d=ROOT/'cache'/m['id']
  if d.exists() and len(list(d.glob('*.png')))==m['frames']:continue
  d.mkdir(parents=True,exist_ok=True)
  subprocess.run(['ffmpeg','-v','error','-i',str(ROOT/'assets/source.mp4'),'-vf',f"select='gte(n,{m['start']})*lt(n,{m['end']})'",'-fps_mode','passthrough','-start_number','0','-y',str(d/'%04d.png')],check=True)

@lru_cache(maxsize=40)
def source_frame(mid,n):
 m=MODULES[mid]
 if not 0<=n<m['frames']:raise ValueError('Frame out of range')
 return Image.open(ROOT/'cache'/mid/f'{n:04d}.png').convert('RGB')

@lru_cache(maxsize=256)
def font(size,bold=False):return ImageFont.truetype(BOLD if bold else FONT,max(5,round(size)))

def patch_background(im,box,clean=False,neighbor_columns=0):
 x0,y0,x1,y1=[int(round(x)) for x in box];x0=max(0,x0);x1=min(im.width,x1);y0=max(0,y0);y1=min(im.height,y1)
 if x1<=x0 or y1<=y0:return (x0,y0,x1,y1)
 a=np.asarray(im)
 # Reconstruct only the glyph strip from adjacent source texture; no full-screen redraw.
 # SUPERAGENT_RESULT_CLEAN_STRIPS: tracked result text can meet a source-frame edge.
 # Use bright neighboring texture samples so antialiased old glyphs cannot become streaks.
 if clean:
  upper=a[max(0,y0-8):y0,x0:x1]
  lower=a[y1:min(im.height,y1+8),x0:x1]
  def texture_row(band):
   if not len(band):return None
   if not neighbor_columns:return np.percentile(band,85,axis=0)
   # Adjacent lines can occupy an entire sampled column while the source scrolls.
   # Nearby columns keep those old vertical strokes out of the replacement texture.
   k=neighbor_columns;pad=np.pad(band,((0,0),(k,k),(0,0)),mode='edge')
   samples=np.concatenate([pad[:,j:j+band.shape[1]] for j in range(2*k+1)],axis=0)
   return np.percentile(samples,90,axis=0)
  top=texture_row(upper)
  bottom=texture_row(lower)
  if top is None:top=bottom
  if bottom is None:bottom=top
  if top is None:raise ValueError('No adjacent source texture for glyph patch')
 else:
  top=a[max(0,y0-3):max(1,y0),x0:x1].mean(axis=0)
  bottom=top if y1>=im.height-1 else a[y1:min(im.height,y1+3),x0:x1].mean(axis=0)
 mix=np.linspace(0,1,y1-y0)[:,None,None]
 fill=top[None]*(1-mix)+bottom[None]*mix
 im.paste(Image.fromarray(np.clip(fill,0,255).astype('uint8')),(x0,y0))
 return (x0,y0,x1,y1)

def fit_font(original,w,h,bold=False):
 candidates=range(max(5,round(h)),max(6,round(h*1.8)+2))
 return min(candidates,key=lambda s:abs(font(s,bold).getlength(original)-w)/max(1,w)+abs((font(s,bold).getbbox(original)[3]-font(s,bold).getbbox(original)[1])-h)/max(1,h))

def wrapped(value,f,maxwidth):
 lines=[]
 for paragraph in value.split('\n'):
  line=''
  for word in paragraph.split(' '):
   test=(line+' '+word).strip()
   if f.getlength(test)>maxwidth and line:lines.append(line);line=word
   else:line=test
  lines.append(line)
 return lines

def compose(mid,n,b,original=False,stats=False):
 if mid=='opening':
  im=opening_renderer.frame(ROOT,n,b,original)
  return (im,{'changedPixels':None,'outsideMasks':0,'slots':['openingName','openingPrompt'],'fidelityScope':'approved source-screen reconstruction; not an original video frame'}) if stats else im
 src=source_frame(mid,n);im=src.copy();masks=[];used=[]
 if not original:
  for sid,track in TRACKS.get(mid,{}).items():
   spec=SLOTS[sid];value=b.get('content',{}).get(sid,spec['default'])
   if value==spec['default']:continue
   item=track.get(str(n))
   if item is None:continue
   value=item.get('prefix','')+value+item.get('suffix','')
   regions=item['regions'];x,y,w,h=item['box'];size=item['size'];f=font(size,spec.get('bold',False))
   maxw=item.get('maxWidth',w);lines=wrapped(value,f,maxw) if spec.get('multiline') else [value]
   if any(f.getlength(line)>maxw+1 for line in lines):raise ValueError(f'{spec["label"]}: text does not fit; shorten it.')
   if len(lines)>item.get('maxLines',1):raise ValueError(f'{spec["label"]}: needs more lines than the source slot; shorten it.')
   # Original glyphs are erased individually, protecting gutters, cards and icons.
   for r in regions:masks.append(patch_background(im,[r[0]-2,r[1]-2,r[0]+r[2]+2,r[1]+r[3]+2],clean=(mid in ('script-result','connections')),neighbor_columns=4 if mid=='connections' else 0))
   draw=ImageDraw.Draw(im)
   fill=tuple(item.get('color',[20,21,23]))
   for j,line in enumerate(lines):
    yy=y+(item['lineOffsets'][j] if j<len(item.get('lineOffsets',[])) else j*item.get('lineHeight',h*1.3))
    text=value if not spec.get('multiline') else line
    # Typing changes follow the source's observed reveal fraction.
    if spec.get('typed'):
     frac=item.get('reveal',1);text=text[:max(0,round(len(text)*frac))]
    anchor='mt' if spec.get('center') else 'lt'
    xx=x+w/2 if spec.get('center') else x
    draw.text((xx,yy),text,font=f,fill=fill,anchor=anchor)
    bb=draw.textbbox((xx,yy),text,font=f,anchor=anchor)
    masks.append(tuple(bb))
   used.append(sid)
 if stats:
  changed=np.any(np.asarray(src)!=np.asarray(im),axis=2);allowed=np.zeros(changed.shape,dtype=bool)
  for x0,y0,x1,y1 in masks:allowed[max(0,int(y0)-1):min(540,int(y1)+2),max(0,int(x0)-1):min(960,int(x1)+2)]=True
  return im,{'changedPixels':int(changed.sum()),'outsideMasks':int(np.logical_and(changed,~allowed).sum()),'slots':used}
 return im

def output_size(b):
 return (1080,1920) if b.get('format','desktop')=='portrait' and ('opening' in sequence(b) or ('ending' in sequence(b) and mobile_ending_renderer.enabled(b))) else {'desktop':(960,540),'portrait':(540,960),'square':(720,720)}[b.get('format','desktop')]

def framed(im,mid,n,b):
 if mid=='ending' and mobile_ending_renderer.enabled(b):return mobile_ending_renderer.frame(n).copy()
 m=MODULES[mid];crop=m.get('crop') if b.get('framing','product')=='product' else None
 # A call tile becomes available at original frame 1007. Before this, preserve the observed joining animation.
 if mid=='agent-call' and b.get('framing','product')=='product' and m['start']+n>=1007:crop=[283,13,329,385]
 if crop:
  x,y,w,h=crop;im=im.crop((x,y,x+w,y+h))
 size=output_size(b)
 if im.size==size:return im
 scale=min(size[0]/im.width,size[1]/im.height)
 w,h=round(im.width*scale),round(im.height*scale)
 canvas=Image.new('RGB',size,(250,249,247));canvas.paste(im.resize((w,h),Image.Resampling.LANCZOS),((size[0]-w)//2,(size[1]-h)//2))
 return canvas

def frame_bytes(mid,n,b,original=False):
 im=framed(compose(mid,n,b,original),mid,n,({**b,'endingLayout':'legacy_fit'} if original and mid=='ending' else b));o=io.BytesIO();im.save(o,'JPEG',quality=92);return o.getvalue()

def render(b,out,progress=lambda x:None):
 validate(b);prepare([mid for mid in sequence(b) if mid!='ending' or not mobile_ending_renderer.enabled(b)]);out=Path(out);out.parent.mkdir(parents=True,exist_ok=True)
 ids=sequence(b);total=sum(MODULES[x]['frames'] for x in ids)
 size=output_size(b)
 silent=out.with_name(out.stem+'-picture.mp4')
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r','24','-i','-','-an','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(silent)]
 encoder=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 mapping=[];outputn=0;outside=0
 try:
  for occurrence,mid in enumerate(ids):
   m=MODULES[mid]
   for n in range(m['frames']):
    if mid=='ending' and mobile_ending_renderer.enabled(b):
     im,stat=None,{'changedPixels':None,'outsideMasks':0,'slots':[],'fidelityScope':'clean portrait end card'}
    else:im,stat=compose(mid,n,b,stats=True)
    outside+=stat['outsideMasks']
    encoder.stdin.write(framed(im,mid,n,b).tobytes())
    mapping.append({'outputFrame':outputn,'module':mid,'occurrence':occurrence,'moduleFrame':n,**(opening_renderer.provenance(n) if mid=='opening' else {'sourceFrame':m['start']+n,'sourceSeconds':(m['start']+n)/24,'timebase':'source-video'}),**stat,**(mobile_ending_renderer.provenance(n) if mid=='ending' and mobile_ending_renderer.enabled(b) else {})});outputn+=1
    if outputn%12==0:progress(round(outputn/total*92))
  encoder.stdin.close()
  if encoder.wait()!=0:raise RuntimeError('FFmpeg picture render failed')
 except Exception:
  encoder.kill();encoder.wait();raise
 mode=b.get('audio','silent')
 # The user's ending is visual-only, including in legacy briefs.
 tail=0
 has_audio=mode=='source' and any(mid not in ['opening','ending'] for mid in ids)
 if not has_audio:silent.replace(out)
 else:
  filters=[]
  for i,mid in enumerate(ids):
   m=MODULES[mid];dur=m['duration']+(tail if i==len(ids)-1 else 0)
   if mode=='source' and mid not in ['opening','ending']:filters.append(f'[1:a]atrim=start={m["start"]/24}:end={m["start"]/24+dur},asetpts=PTS-STARTPTS,apad,atrim=duration={dur}[a{i}]')
   else:filters.append(f'anullsrc=r=48000:cl=stereo,atrim=duration={m["duration"]}[a{i}]')
  filters.append(''.join(f'[a{i}]' for i in range(len(ids)))+f'concat=n={len(ids)}:v=0:a=1[a]')
  subprocess.run(['ffmpeg','-v','error','-y','-i',str(silent),'-i',str(ROOT/'assets/source.mp4'),'-filter_complex',';'.join(filters),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(total/24+tail),'-movflags','+faststart',str(out)],check=True)
  silent.unlink()
 subprocess.run(['ffmpeg','-v','error','-i',str(out),'-f','null','-'],check=True)
 record={'brief':b,'sequence':ids,'width':size[0],'height':size[1],'fps':24,'frames':total,'duration':total/24,'audioTailSeconds':tail,'audioDuration':total/24 if has_audio else 0,'endingAudio':'silent','audioPolicyVersion':2,'method':'Approved source-screen opening with authored timing; other modules edit decoded source frames at native cadence','openingPolicyVersion':1,'outsideEditMasks':outside,'fullDecode':'passed','sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'frameMap':mapping}
 if ids[-1]=='ending' and mobile_ending_renderer.enabled(b):
  record['portraitEndingCheck']=mobile_ending_renderer.verify_portrait_end(out)
 out.with_suffix('.json').write_text(json.dumps(record,separators=(',',':')))
 progress(100);return record

if __name__=='__main__':
 import argparse
 a=argparse.ArgumentParser();a.add_argument('--brief',required=True);a.add_argument('--out',required=True);args=a.parse_args()
 b=json.loads(Path(args.brief).read_text());r=render(b,args.out,lambda x:print(f'{x}%',flush=True));print(json.dumps({k:v for k,v in r.items() if k not in ['frameMap','brief']}))
