#!/usr/bin/env node
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),base=path.join(root,'assets/studio');
const args=process.argv.slice(2),flags={};for(let i=0;i<args.length;i+=2)flags[args[i].replace(/^--/,'')]=args[i+1];
let html=await fs.readFile(path.join(base,'index.html'),'utf8'),css=await fs.readFile(path.join(base,'studio.css'),'utf8');
for(const name of ['Geist-Regular.woff2','Geist-Medium.woff2','InterVariable.woff2'])css=css.replace(`fonts/${name}`,'data:font/woff2;base64,'+(await fs.readFile(path.join(base,'fonts',name))).toString('base64'));
html=html.replace('<link rel="stylesheet" href="studio.css">',()=>'<style>'+css+'</style>');
for(const name of ['engine.js','intake.js','sound.js','studio.js']){const script=(await fs.readFile(path.join(base,name),'utf8')).replace(/<\/script/gi,'<\\/script');html=html.replace(`<script src="${name}"></script>`,()=>'<script>'+script+'</script>');}
html=html.replace('src="base44-logo.svg"','src="data:image/svg+xml;base64,'+(await fs.readFile(path.join(base,'base44-logo.svg'))).toString('base64')+'"');
if(flags.config){const config=JSON.parse(await fs.readFile(flags.config,'utf8'));html=html.replace('<script>',()=>'<script>window.__PROMPT_CONFIG__='+JSON.stringify(config).replace(/</g,'\\u003c')+';</script><script>');}
const output=path.resolve(flags.output||'promptcapture.html');await fs.mkdir(path.dirname(output),{recursive:true});await fs.writeFile(output,html);console.log(output);
