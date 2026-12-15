from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlparse,parse_qs
from pathlib import Path
import json,threading,time,copy,sys,re
import engine
ROOT=engine.ROOT
state={'running':False,'progress':0,'error':None,'file':None}
lock=threading.Lock()
def read_brief():return json.loads((ROOT/'brief.json').read_text())
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**k):super().__init__(*a,directory=str(ROOT),**k)
 def log_message(self,*a):pass
 def send(self,obj,code=200,content='application/json'):
  data=obj if isinstance(obj,bytes) else json.dumps(obj).encode();self.send_response(code);self.send_header('Content-Type',content);self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 def send_head(self):
  path=Path(self.translate_path(self.path));header=self.headers.get('Range')
  if header and path.is_file() and path.suffix=='.mp4':
   size=path.stat().st_size;match=re.fullmatch(r'bytes=(\d*)-(\d*)',header)
   if not match:return self.send_error(416,'Unsupported byte range')
   a,b=match.groups();start=int(a) if a else max(0,size-int(b or 0));end=min(size-1,int(b) if a and b else size-1)
   if start>=size or end<start:return self.send_error(416,'Range outside file')
   f=path.open('rb');f.seek(start);self.range_remaining=end-start+1
   self.send_response(206);self.send_header('Content-Type','video/mp4');self.send_header('Accept-Ranges','bytes');self.send_header('Content-Range',f'bytes {start}-{end}/{size}');self.send_header('Content-Length',str(self.range_remaining));self.end_headers();return f
  return super().send_head()
 def copyfile(self,source,outputfile):
  if not hasattr(self,'range_remaining'):return super().copyfile(source,outputfile)
  while self.range_remaining:
   data=source.read(min(65536,self.range_remaining))
   if not data:break
   outputfile.write(data);self.range_remaining-=len(data)
 def do_GET(self):
  u=urlparse(self.path);q=parse_qs(u.query)
  try:
   if u.path=='/api/library':return self.send(engine.LIB)
   if u.path=='/api/brief':return self.send(read_brief())
   if u.path=='/api/render-status':return self.send(state.copy())
   if u.path=='/api/frame':
    mid=q.get('module',['activation'])[0];n=int(q.get('frame',['0'])[0]);original=q.get('original',['0'])[0]=='1'
    if mid not in engine.MODULES:raise ValueError('Unknown module')
    b=read_brief()
    if q.get('reduced',['0'])[0]=='1':b={**b,'openingReducedMotion':True}
    return self.send(engine.frame_bytes(mid,n,b,original),content='image/jpeg')
   if u.path=='/':self.path='/index.html'
   return super().do_GET()
  except (ValueError,KeyError,FileNotFoundError) as e:return self.send({'error':str(e)},400)
 def do_POST(self):
  try:
   length=int(self.headers.get('Content-Length','0'))
   if length>100000:raise ValueError('Brief exceeds 100 kB')
   data=json.loads(self.rfile.read(length) or b'{}')
   if self.path=='/api/brief':
    engine.validate(data)
    # Preflight edited slots on every frame before accepting content.
    for mid in set(engine.sequence(data)):
     for n in range(engine.MODULES[mid]['frames']):engine.compose(mid,n,data)
    with lock:
     p=ROOT/'brief.tmp';p.write_text(json.dumps(data,indent=2));p.replace(ROOT/'brief.json')
    return self.send({'saved':True,'sequence':engine.sequence(data)})
   if self.path=='/api/render':
    with lock:
     if state['running']:return self.send({'error':'A render is already running.'},409)
     b=read_brief();state.update(running=True,progress=0,error=None,file=None)
    def work():
     try:
      name=f'superagent-{int(time.time())}.mp4';engine.render(b,ROOT/'renders'/name,lambda v:state.update(progress=v));state.update(file='renders/'+name)
     except Exception as e:state.update(error=str(e))
     finally:state.update(running=False)
    threading.Thread(target=work,daemon=True).start();return self.send({'started':True})
   return self.send({'error':'Not found'},404)
  except Exception as e:return self.send({'error':str(e)},400)
if __name__=='__main__':
 (ROOT/'renders').mkdir(exist_ok=True);engine.prepare();port=int(sys.argv[1]) if len(sys.argv)>1 else 4187
 print(f'Superagent Capture: http://127.0.0.1:{port}',flush=True)
 ThreadingHTTPServer(('127.0.0.1',port),Handler).serve_forever()
