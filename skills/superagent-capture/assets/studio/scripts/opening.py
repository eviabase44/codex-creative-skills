"""Approved source-screen opening, rendered by its original canvas implementation."""
from pathlib import Path
from functools import lru_cache
import hashlib,json,os,subprocess,threading
from PIL import Image
_lock=threading.Lock()

def check_content(b):
 c=b.get('content',{})
 name=c.get('openingName','');prompt=c.get('openingPrompt','')
 if not isinstance(name,str) or not name.strip() or len(name)>16:raise ValueError('Opening requires content.openingName: the story person’s name, 1–16 characters.')
 if not isinstance(prompt,str) or not prompt.strip() or len(prompt)>180:raise ValueError('Opening requires content.openingPrompt: the current story task, up to two lines.')
 return {'name':name,'prompt':prompt,'reducedMotion':bool(b.get('openingReducedMotion',False))}

@lru_cache(maxsize=8)
def identity(root):
 p=Path(root)/'opening';h=hashlib.sha256()
 for f in sorted(p.rglob('*')):
  if f.is_file():h.update(str(f.relative_to(p)).encode());h.update(f.read_bytes())
 return h.hexdigest()

def provenance(n):
 sf=469+min(24,n-104) if n>=104 else None
 return {'sourceFrame':sf,'sourceSeconds':sf/24 if sf is not None else None,'sourceImage':'opening/references/opening-source.png' if n<104 else None,'timebase':'authored-opening-v1','phase':'greeting' if n<16 else 'prompt' if n<88 else 'submit' if n<92 else 'match-zoom' if n<104 else 'source-preparation' if n<129 else 'reading-hold'}

def cache_dir(root,b):
 settings=check_content(b)
 key=hashlib.sha256(json.dumps([identity(str(root)),settings],sort_keys=True).encode()).hexdigest()[:24]
 d=root/'cache'/'opening'/key
 with _lock:
  if not (d/'complete.json').exists():
   d.mkdir(parents=True,exist_ok=True)
   brief=d/'settings.json';brief.write_text(json.dumps(settings))
   result=subprocess.run([os.environ.get('SUPERAGENT_NODE','node'),str(root/'opening/render-frames.cjs'),str(brief),str(d)],capture_output=True,text=True)
   if result.returncode:raise ValueError('Opening render failed: '+(result.stderr or result.stdout).strip()[-1500:])
 return d

def frame(root,n,b,original=False):
 if not 0<=n<144:raise ValueError('Opening frame out of range')
 if original:
  p=root/'opening'/('references/opening-source.png' if n<104 else f'assets/preparing/{51+min(24,n-104):04d}.png')
  return Image.open(p).convert('RGB')
 return Image.open(cache_dir(root,b)/f'{n:04d}.png').convert('RGB')
