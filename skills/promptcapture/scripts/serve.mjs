#!/usr/bin/env node
import http from 'node:http';
import fs from 'node:fs/promises';
import path from 'node:path';
import os from 'node:os';
import {fileURLToPath} from 'node:url';
import {randomUUID} from 'node:crypto';
import {spawn} from 'node:child_process';
import {createRequire} from 'node:module';
const here=path.dirname(fileURLToPath(import.meta.url)), root=path.resolve(here,'..'), webroot=path.join(root,'assets/studio');
const require=createRequire(import.meta.url), E=require('../assets/studio/engine.js');
const args=process.argv.slice(2), flags={};for(let i=0;i<args.length;i+=2)flags[args[i].replace(/^--/,'')]=args[i+1];
const port=Number(flags.port||4173), outputDir=path.resolve(flags['output-dir']||path.join(process.cwd(),'renders'));
const workDir=await fs.mkdtemp(path.join(os.tmpdir(),'prompt-studio-'));
await fs.mkdir(outputDir,{recursive:true});
const jobs=new Map();let active=null;
const mime={'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8','.woff2':'font/woff2','.png':'image/png','.svg':'image/svg+xml','.mp4':'video/mp4'};
function json(res,status,value){res.writeHead(status,{'Content-Type':'application/json','Cache-Control':'no-store'});res.end(JSON.stringify(value));}
const server=http.createServer(async(req,res)=>{
  try{
    const host=req.headers.host;if(host!==`127.0.0.1:${port}`&&host!==`localhost:${port}`){json(res,403,{error:'Local access only'});return;}
    if(req.headers.origin&&![`http://127.0.0.1:${port}`,`http://localhost:${port}`].includes(req.headers.origin)){json(res,403,{error:'Origin not allowed'});return;}
    const url=new URL(req.url,`http://127.0.0.1:${port}`), route=decodeURIComponent(url.pathname);
    if(route==='/api/health'){json(res,200,{service:'promptcapture'});return;}
    if(route==='/api/render'&&req.method==='POST'){
      if(active){json(res,409,{error:'A video is already rendering. Try again when it finishes.'});return;}
      let body='';for await(const chunk of req){body+=chunk;if(body.length>4000000){json(res,413,{error:'Take is too large'});return;}}
      const config=E.normalize(JSON.parse(body));if(E.compile(config).duration>180000){json(res,400,{error:'Maximum 180 seconds per take. Split longer sequences.'});return;}
      const id=randomUUID(), filename=`prompt-${id.slice(0,8)}.mp4`, configPath=path.join(workDir,id+'.json'),outputPath=path.join(outputDir,filename);
      await fs.writeFile(configPath,JSON.stringify(config));
      const job={id,state:'rendering',progress:0,filename,url:'/renders/'+filename};jobs.set(id,job);active=id;
      const child=spawn(process.execPath,[path.join(here,'render.mjs'),'--config',configPath,'--output',outputPath],{stdio:['ignore','pipe','pipe']});job.child=child;
      let buffer='',error='';child.stdout.on('data',data=>{buffer+=data;const lines=buffer.split('\n');buffer=lines.pop();for(const line of lines){try{const status=JSON.parse(line);job.progress=status.progress??job.progress;}catch{}}});
      child.stderr.on('data',d=>error=(error+d).slice(-6000));
      child.on('error',e=>{job.state='failed';job.error=e.message;active=null;delete job.child;});
      child.on('exit',code=>{job.state=code===0?'complete':'failed';if(code!==0)job.error=error||'Renderer stopped.';else job.progress=100;active=null;delete job.child;fs.rm(configPath,{force:true});});
      json(res,202,{id});return;
    }
    if(route.startsWith('/api/jobs/')){const job=jobs.get(route.split('/').pop());if(!job){json(res,404,{error:'Unknown render'});return;}const {child,...safe}=job;json(res,200,safe);return;}
    if(!['GET','HEAD'].includes(req.method)){json(res,405,{error:'Method not allowed'});return;}
    let file;
    if(route.startsWith('/renders/')){const name=path.basename(route);if(![...jobs.values()].some(j=>j.filename===name&&j.state==='complete')){json(res,404,{error:'Not found'});return;}file=path.join(outputDir,name);}
    else{file=path.resolve(webroot,'.'+(route==='/'?'/index.html':route));if(!file.startsWith(webroot+path.sep)){json(res,403,{error:'Not allowed'});return;}}
    const data=await fs.readFile(file);res.writeHead(200,{'Content-Type':mime[path.extname(file)]||'application/octet-stream','Cache-Control':'no-cache',...(route.startsWith('/renders/')?{'Content-Disposition':`attachment; filename="${path.basename(file)}"`}:{})});res.end(req.method==='HEAD'?undefined:data);
  }catch(e){json(res,e.code==='ENOENT'?404:400,{error:e.message});}
});
server.listen(port,'127.0.0.1',()=>console.log(`PromptCapture: http://127.0.0.1:${port}\nVideo output: ${outputDir}`));
async function close(){for(const job of jobs.values())job.child?.kill();server.close();await fs.rm(workDir,{recursive:true,force:true});process.exit(0);}
process.on('SIGINT',close);process.on('SIGTERM',close);
