// Headless adapter for the approved canvas. No generated UI or remote assets.
const fs=require('fs'),path=require('path'),http=require('http');
const root=__dirname,settings=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),out=path.resolve(process.argv[3]);
let pw;try{pw=require(process.env.PLAYWRIGHT_MODULE||'playwright')}catch{pw=require(path.join(require('os').homedir(),'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright'))}
(async()=>{let browser,server;try{
 server=http.createServer((req,res)=>{const u=new URL(req.url,'http://local'),file=path.resolve(root,'.'+(u.pathname==='/'?'/render.html':decodeURIComponent(u.pathname)));if(!file.startsWith(root+path.sep)){res.writeHead(403);return res.end()}const types={'.html':'text/html','.js':'text/javascript','.css':'text/css','.png':'image/png','.woff2':'font/woff2'};res.setHeader('Content-Type',types[path.extname(file)]||'application/octet-stream');fs.createReadStream(file).on('error',()=>{res.writeHead(404);res.end()}).pipe(res)});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));browser=await pw.chromium.launch({headless:true,channel:process.env.SUPERAGENT_BROWSER_CHANNEL||'chrome'});
 const page=await browser.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1,reducedMotion:settings.reducedMotion?'reduce':'no-preference'}),errors=[];
 page.on('pageerror',e=>errors.push(e.message));await page.goto(`http://127.0.0.1:${server.address().port}/?capture=1`);await page.waitForFunction(()=>window.Preview?.ready);
 await page.evaluate(s=>{Preview.apply(s);Preview.setReduced(s.reducedMotion)},settings);
 const map=[];for(let n=0;n<144;n++){const data=await page.evaluate(n=>({map:Preview.draw(n),png:Preview.canvas.toDataURL('image/png').split(',')[1]}),n);map.push(data.map);fs.writeFileSync(path.join(out,`${String(n).padStart(4,'0')}.png`),Buffer.from(data.png,'base64'))}
 if(errors.length)throw Error(errors.join('\n'));
 fs.writeFileSync(path.join(out,'complete.json'),JSON.stringify({settings,frames:144,width:1080,height:1920,fps:24,map}));
 }finally{await browser?.close();server?.close()}})().catch(e=>{console.error(e.message);process.exitCode=1});
