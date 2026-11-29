#!/usr/bin/env node
import fs from 'node:fs/promises';
import path from 'node:path';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url), intake=require('../assets/studio/intake.js'),E=require('../assets/studio/engine.js');
const args=process.argv.slice(2),f={};for(let i=0;i<args.length;i+=2)f[args[i].replace(/^--/,'')]=args[i+1];
if(!f.input||!f.output)throw Error('Use --input agent-handoff.json --output take.json');
const take=intake.prepare(await fs.readFile(path.resolve(f.input),'utf8'));
const out=path.resolve(f.output);await fs.mkdir(path.dirname(out),{recursive:true});await fs.writeFile(out,JSON.stringify(take,null,2));
console.log(JSON.stringify({take:out,prompt:take.prompt,source:take.origin.agent,width:take.export.width,height:take.export.height,duration:E.compile(take).duration/1000}));
