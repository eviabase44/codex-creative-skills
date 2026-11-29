#!/usr/bin/env node
import fs from 'node:fs/promises';
import path from 'node:path';
import os from 'node:os';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {createRequire} from 'node:module';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
const here=path.dirname(fileURLToPath(import.meta.url)), root=path.resolve(here,'..');
const require=createRequire(import.meta.url), E=require('../assets/studio/engine.js'), S=require('../assets/studio/sound.js');
const args=process.argv.slice(2), flags={};
for(let i=0;i<args.length;i+=2){if(!args[i].startsWith('--')||args[i+1]===undefined)throw Error('Use --config take.json --output video.mp4 [--width 1920 --height 1080 --fps 30]');flags[args[i].slice(2)]=args[i+1];}
async function loadPlaywright(){
  const candidates=['playwright',process.env.PLAYWRIGHT_MODULE,path.join(os.homedir(),'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')].filter(Boolean);
  for(const candidate of candidates){try{return require(candidate);}catch{}}
  throw Error('Playwright is missing. Run npm install in the skill folder, then npx playwright install chromium. Or set PLAYWRIGHT_MODULE to its package directory.');
}
const input=flags.config?JSON.parse(await fs.readFile(path.resolve(flags.config),'utf8')):E.defaults;
const config=E.normalize(input);
for(const key of ['width','height','fps'])if(flags[key]!==undefined)config.export[key]=Number(flags[key]);
if(flags.width!==undefined||flags.height!==undefined){config.canvas.width=config.export.width;config.canvas.height=config.export.height;}
const c=E.normalize(config), timeline=E.compile(c);
if(timeline.duration>180000)throw Error('This render exceeds 180 seconds. Split it into separate takes.');
const out=path.resolve(flags.output||'prompt-take.mp4');
let metadataPath=out.replace(/\.mp4$/i,'')+'.json';
if(flags.config&&path.resolve(flags.config)===metadataPath)metadataPath=out.replace(/\.mp4$/i,'')+'.render.json';
await fs.mkdir(path.dirname(out),{recursive:true});
for(const file of [out,metadataPath])try{await fs.access(file);throw Error('Output already exists. Choose a new path: '+file);}catch(e){if(e.code!=='ENOENT')throw e;}
const partial=out.replace(/\.mp4$/i,'')+'.partial.mp4';
const {chromium}=await loadPlaywright();
let browser,encoder,encoding,audioDir,stderr='';
function report(data){process.stdout.write(JSON.stringify(data)+'\n');}
try{
  const total=Math.ceil(timeline.duration/1000*c.export.fps-1e-7), duration=total/c.export.fps;
  const audioIncluded=S.markers(timeline).length>0;
  const audioArgs=[];
  if(audioIncluded){
    audioDir=await fs.mkdtemp(path.join(os.tmpdir(),'promptcapture-audio-'));
    const wavPath=path.join(audioDir,'typing.wav');
    await fs.writeFile(wavPath,S.wav(S.render(timeline,{durationMs:duration*1000,fps:c.export.fps})));
    audioArgs.push('-i',wavPath,'-map','0:v:0','-map','1:a:0','-c:a','aac','-b:a','192k','-ar',String(S.SAMPLE_RATE),'-t',String(duration));
  }else audioArgs.push('-an');
  const launch={headless:true};
  if(process.env.CHROMIUM_PATH)launch.executablePath=process.env.CHROMIUM_PATH;
  else try{await fs.access(chromium.executablePath());launch.executablePath=chromium.executablePath();}catch{launch.channel='chrome';}
  browser=await chromium.launch(launch);
  const page=await browser.newPage({viewport:{width:c.export.width,height:c.export.height},deviceScaleFactor:1});
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.join(root,'assets/studio/index.html')).href+'?capture=1');
  await page.waitForFunction(()=>Boolean(window.PromptStudio));
  await page.evaluate(async cfg=>{await window.PromptStudio.ready;window.PromptStudio.configure(cfg);await window.PromptStudio.settle();window.PromptStudio.seek(0);},c);
  encoder=spawn(process.env.FFMPEG_PATH||'ffmpeg',['-hide_banner','-loglevel','error','-y','-f','image2pipe','-vcodec','png','-framerate',String(c.export.fps),'-i','pipe:0',...audioArgs,'-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',partial],{stdio:['pipe','ignore','pipe']});
  encoder.stderr.on('data',d=>stderr=(stderr+d).slice(-6000));
  let encoderError;
  encoding=new Promise(resolve=>{encoder.once('error',error=>{encoderError=error;resolve({code:-1});});encoder.once('exit',code=>resolve({code}));});
  encoder.stdin.on('error',error=>{encoderError=error;});
  report({state:'rendering',progress:0,frames:total,duration:total/c.export.fps});
  for(let i=0;i<total;i++){
    if(encoderError)throw encoderError;
    await page.evaluate(ms=>window.PromptStudio.seek(ms),i===total-1?timeline.duration:i*1000/c.export.fps);
    const image=await page.screenshot({type:'png',animations:'disabled'});
    if(!encoder.stdin.write(image))await Promise.race([once(encoder.stdin,'drain'),encoding.then(()=>{throw Error(stderr||'Video encoder stopped.');})]);
    if(i%Math.max(1,Math.floor(total/25))===0)report({state:'rendering',progress:Math.floor((i+1)/total*100)});
  }
  encoder.stdin.end();const result=await encoding;
  if(result.code!==0)throw Error(stderr||'ffmpeg failed');
  if(errors.length)throw Error('Browser errors: '+errors.join('; '));
  await fs.rename(partial,out);
  await fs.writeFile(metadataPath,JSON.stringify({config:c,render:{width:c.export.width,height:c.export.height,fps:c.export.fps,frames:total,duration:total/c.export.fps,audio:audioIncluded?{codec:'aac',sampleRate:S.SAMPLE_RATE,channels:1,style:c.audio.style,volume:c.audio.volume,events:S.markers(timeline).length}:null,method:'Deterministic browser frames and synthesized keystrokes encoded with FFmpeg; no AI generation or real model submission.'}},null,2));
  report({state:'complete',progress:100,output:out,frames:total,duration:total/c.export.fps});
}catch(error){encoder?.kill();await fs.rm(partial,{force:true}).catch(()=>{});process.stderr.write(error.message+'\n');process.exitCode=1;}
finally{await browser?.close();if(audioDir)await fs.rm(audioDir,{recursive:true,force:true});}
