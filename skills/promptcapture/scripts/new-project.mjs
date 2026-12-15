import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const args={};for(let i=2;i<process.argv.length;i++){const k=process.argv[i];if(k==='--example')args.example=true;else if(['--output','--brief'].includes(k))args[k.slice(2)]=process.argv[++i];else throw Error('Unknown option: '+k);}
if(!args.output||(!args.example&&!args.brief)||args.example&&args.brief)throw Error('Use --output NEW_PATH and either --brief FILE or --example.');
const target=path.resolve(args.output);if(fs.existsSync(target))throw Error('Destination already exists: '+target);
const example=JSON.parse(fs.readFileSync(path.join(root,'assets/studio/brief.json'),'utf8'));
let brief=example;if(!args.example){const supplied=JSON.parse(fs.readFileSync(path.resolve(args.brief),'utf8'));
for(const k of ['name','appName','device','prompt'])if(typeof supplied[k]!=='string'||!supplied[k].trim())throw Error('Missing '+k);
if(!['desktop','mobile'].includes(supplied.device))throw Error('Device must be desktop or mobile');
const allowed=['greeting','send','build','code','macro','files','screen'];if(!Array.isArray(supplied.sequence)||!supplied.sequence.length||supplied.sequence.some(x=>!allowed.includes(x)))throw Error('Invalid sequence');
if(supplied.sequence.includes('macro')&&(!Array.isArray(supplied.macro)||supplied.macro.length!==3))throw Error('Macro requires three text slots');
if(supplied.sequence.includes('screen')&&!supplied.followup)throw Error('Screen closeup requires followup');
if(supplied.sequence.includes('build')&&(!supplied.storyId||!Array.isArray(supplied.features)||supplied.features.length!==3))throw Error('Build requires storyId and three features');
if(supplied.sequence.some(x=>['build','files','code'].includes(x))&&(!Array.isArray(supplied.files)||supplied.files.length<4))throw Error('Build/files/code requires at least four relevant file labels');
if(supplied.sequence.includes('code')&&!supplied.code)throw Error('Code insert requires actual story code');
brief={version:2,storyId:supplied.storyId||supplied.appName.toLowerCase().replace(/[^a-z0-9]+/g,'-'),followup:'',macro:['','',''],features:[],suggestions:['',''],files:[],code:'',storyApp:null,...supplied};}
fs.mkdirSync(path.dirname(target),{recursive:true});fs.cpSync(path.join(root,'assets/studio'),target,{recursive:true});
if(!args.example)fs.rmSync(path.join(target,'story-app'),{recursive:true,force:true});
fs.writeFileSync(path.join(target,'brief.json'),JSON.stringify(brief,null,2));fs.writeFileSync(path.join(target,'project-brief.js'),'window.PROMPT_BRIEF = '+JSON.stringify(brief)+';\n');fs.writeFileSync(path.join(target,'story-binding.js'),'window.STORY_APP = '+JSON.stringify(brief.storyApp||null)+';\n');
let html=fs.readFileSync(path.join(target,'index.html'),'utf8');html=html.replace('<script src="engine.js">','<script src="project-brief.js"></script><script src="engine.js">');fs.writeFileSync(path.join(target,'index.html'),html);
console.log(target);console.log('Edit this project copy. Bind and capture the matching app before a build export.');
