#!/usr/bin/env node
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {spawn} from 'node:child_process';
const here=path.dirname(fileURLToPath(import.meta.url)),require=createRequire(import.meta.url),intake=require('../assets/studio/intake.js');
const args=process.argv.slice(2),f={};for(let i=0;i<args.length;i+=2)f[args[i].replace(/^--/,'')]=args[i+1];
if(!f.input||!f.output)throw Error('Use --input agent-handoff.json --output video.mp4 [--html prototype.html]');
const output=path.resolve(f.output),takePath=output.replace(/\.mp4$/i,'')+'.take.json';
for(const file of [output,takePath,f.html&&path.resolve(f.html)].filter(Boolean)){try{await fs.access(file);throw Error('Output already exists: '+file);}catch(e){if(e.code!=='ENOENT')throw e;}}
const take=intake.prepare(await fs.readFile(path.resolve(f.input),'utf8'));
await fs.mkdir(path.dirname(output),{recursive:true});await fs.writeFile(takePath,JSON.stringify(take,null,2));
const run=(script,args)=>new Promise((resolve,reject)=>{const child=spawn(process.execPath,[path.join(here,script),...args],{stdio:'inherit'});child.on('error',reject);child.on('exit',code=>code===0?resolve():reject(Error(script+' failed with code '+code)));});
await run('render.mjs',['--config',takePath,'--output',output]);
if(f.html)await run('build-standalone.mjs',['--config',takePath,'--output',path.resolve(f.html)]);
console.log(JSON.stringify({video:output,take:takePath,html:f.html&&path.resolve(f.html)}));
