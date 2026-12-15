(()=>{
'use strict';
const W=1080,H=1920,FPS=24,TOTAL=144,BG='#f7f6f4',INK='#111111';
const canvas=document.querySelector('#film'),ctx=canvas.getContext('2d');
const defaults={stories:[{id:'load-in',name:'Camille',agent:'Load-In',prompt:'Turn my event notes into a load-in plan with owners and times.'},{id:'order-reply',name:'Miles',agent:'Harbor',prompt:'Check order 1048 and draft a reply with pickup details.'}]};
let story={...defaults.stories[0]},f=0,playing=false,start=0,source,preparing=[],reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const ease=gsap.parseEase('power2.inOut');
const mark='M205.838 180C207.164 180 208.436 180.527 209.374 181.464L215.259 187.35C216.643 188.734 216.828 190.919 215.645 192.478C193.731 221.352 159.044 240 120 240C80.908 240 46.182 221.307 24.273 192.372C23.092 190.813 23.279 188.63 24.661 187.247L30.445 181.464C31.382 180.527 32.654 180 33.98 180L205.838 180Z M120 0C186.274 0 240 53.726 240 120C240 124.349 239.767 128.643 239.315 132.872C239.174 134.2 238.566 135.433 237.621 136.378L225.757 148.243C224.632 149.368 223.106 150 221.515 150L18.485 150C16.894 150 15.368 149.368 14.243 148.243L2.378 136.378C1.433 135.433 0.825 134.2 0.684 132.872C0.232 128.643 0 124.349 0 120C0 53.726 53.726 0 120 0Z';
function rect(x,y,w,h,r,fill){ctx.fillStyle=fill;ctx.beginPath();ctx.roundRect(x,y,w,h,r);ctx.fill()}
function text(s,x,y,size,weight=400,align='left',color=INK){ctx.font=`${weight} ${size}px Geist`;ctx.fillStyle=color;ctx.textAlign=align;ctx.textBaseline='alphabetic';ctx.fillText(s,x,y)}
function line(x,y,a,b,color=INK,width=5){ctx.strokeStyle=color;ctx.lineWidth=width;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(a,b);ctx.stroke()}
function wrap(s,max){ctx.font='400 40px Geist';const lines=[''];for(const word of s.split(' ')){let i=lines.length-1,next=lines[i]?lines[i]+' '+word:word;if(ctx.measureText(next).width>max&&lines[i])lines.push(word);else lines[i]=next}return lines}
function rawOpening(frame){
 ctx.drawImage(source,0,0);
 // Source pixels retain all unedited layout, artwork, controls, texture and status bar.
 rect(125,1166,956,314,0,BG);
 text('Hey '+story.name+',',603,1255,82,600,'center');
 text('What can I do for you',603,1353,82,600,'center');text('today?',603,1451,82,600,'center');
 rect(203,2339,336,122,61,'#efede9');
 ctx.save();ctx.translate(243,2380);ctx.scale(40/240,40/240);ctx.fillStyle='#000';ctx.fill(new Path2D(mark));ctx.restore();
 text('Base 1',305,2415,39,500);line(477,2395,489,2407);line(489,2407,501,2395);
 // Keep the reference composer dimensions; prompts use a verified two-line budget.
 rect(59,2223,1095,108,12,'#fcfcfc');
 const progress=Math.max(0,Math.min(1,(frame-16)/48));
 const typed=story.prompt.slice(0,Math.ceil(story.prompt.length*progress));
 const lines=wrap(typed,1048);if(lines.length>2)throw Error('Prompt exceeds the two-line reference composer. Shorten the story copy.');
 if(!typed)text('Type a message...',66,2270,40,400,'left','#605e5b');
 else{lines.forEach((s,i)=>text(s,66,2268+i*52,40));if(frame<88&&Math.floor(frame/9)%2===0){const last=lines.at(-1);ctx.font='400 40px Geist';const x=66+ctx.measureText(last).width;line(x+2,2235+(lines.length-1)*52,x+2,2275+(lines.length-1)*52,INK,2)}}
 const active=typed.length>0;rect(1020,2340,120,120,60,active?'#111111':'#eaeaea');
 const color=active?'#ffffff':'#969696';line(1080,2417,1080,2386,color,5);line(1068,2398,1080,2386,color,5);line(1080,2386,1092,2398,color,5);
 if(frame>=88&&frame<96){const t=(frame-88)/8;ctx.save();ctx.globalAlpha=(1-t)*.8;ctx.beginPath();ctx.arc(1080,2400,27+t*31,0,Math.PI*2);ctx.strokeStyle='#fff';ctx.lineWidth=4;ctx.stroke();ctx.restore()}
 if(frame>=92){ctx.save();ctx.globalAlpha=Math.min(1,(frame-92)/6);ctx.fillStyle=BG;ctx.fillRect(0,0,1206,2622);ctx.restore();ctx.drawImage(source,507,926,192,192,507,926,192,192)}
}
function draw(frame){
 f=Math.max(0,Math.min(TOTAL-1,Math.round(frame)));ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;ctx.fillStyle=BG;ctx.fillRect(0,0,W,H);
 if(f<104){
  const base=H/2622,p=reduced?0:ease(Math.max(0,Math.min(1,(f-92)/12))),zoom=1+p*(2.7*96/(192*base)-1);
  const centerY=1022*base*(1-p)+850*p;
  ctx.save();ctx.translate(540,centerY);ctx.scale(base*zoom,base*zoom);ctx.translate(-603,-1022);rawOpening(f);ctx.restore();
 }else{
  const n=Math.min(24,f-104),im=preparing[n];
  ctx.fillStyle='#faf8f9';ctx.fillRect(0,0,W,H);
  // Keep every source frame in its native order. The product crop is the new mobile adaptation.
  ctx.save();ctx.translate(540,850);ctx.scale(2.7,2.7);ctx.translate(-480,-254);ctx.drawImage(im,0,0);ctx.restore();
  // Feather only the empty outer source edges into the portrait background.
  const top=850-254*2.7,bottom=top+540*2.7;
  for(const [a,b,reverse] of [[top-1,top+36,false],[bottom-36,bottom+1,true]]){const g=ctx.createLinearGradient(0,a,0,b);g.addColorStop(reverse?1:0,'#faf8f9');g.addColorStop(reverse?0:1,'rgba(250,248,249,0)');ctx.fillStyle=g;ctx.fillRect(0,a,W,b-a)}
 }
 document.querySelector('#scrub').value=f;document.querySelector('#time').value=`${(f/FPS).toFixed(2)} / 6.00s`;
 return {frame:f,phase:f<16?'greeting':f<88?'prompt':f<92?'submit':f<104?'match-zoom':f<129?'source-preparation':'reading-hold',sourceFrame:f>=104?469+Math.min(24,f-104):null};
}
function pause(){playing=false;document.querySelector('#play').textContent='Play preview'}
function tick(t){if(!playing)return;const n=Math.floor((t-start)/1000*FPS);draw(n);if(n>=TOTAL-1)return pause();requestAnimationFrame(tick)}
function play(){if(f>=TOTAL-1)f=0;playing=true;start=performance.now()-f/FPS*1000;document.querySelector('#play').textContent='Pause';requestAnimationFrame(tick)}
function apply(d){pause();const next={...story,...d};if(!next.name.trim()||next.name.length>16)throw Error('Use a name of 1–16 characters.');ctx.font='600 82px Geist';if(ctx.measureText('Hey '+next.name+',').width>956)throw Error('Name does not fit the reference greeting.');if(!next.prompt.trim()||wrap(next.prompt,1048).length>2||wrap(next.prompt,1048).some(line=>ctx.measureText(line).width>1048))throw Error('Prompt is too long for this screen.');story=next;document.querySelector('#name').value=story.name;document.querySelector('#prompt').value=story.prompt;draw(0)}
function load(src){const i=new Image();i.src=src;return i.decode().then(()=>i)}
const ready=Promise.all([load('references/opening-source.png'),Promise.all(Array.from({length:25},(_,i)=>load(`assets/preparing/${String(i+51).padStart(4,'0')}.png`))),...['400','500','600'].map(w=>document.fonts.load(w+' 82px Geist'))]).then(r=>{source=r[0];preparing=r[1];document.querySelector('#reduced').checked=reduced;apply(story);window.Preview.ready=true});
document.querySelector('#play').onclick=()=>playing?pause():play();document.querySelector('#restart').onclick=()=>{pause();draw(0)};document.querySelector('#scrub').oninput=e=>{pause();draw(+e.target.value)};
document.querySelectorAll('[data-frame]').forEach(b=>b.onclick=()=>{pause();draw(+b.dataset.frame)});
document.querySelector('#story').onchange=e=>apply(defaults.stories.find(s=>s.id===e.target.value));
for(const id of ['name','prompt'])document.querySelector('#'+id).onchange=e=>{try{apply({[id]:e.target.value})}catch(error){alert(error.message);e.target.value=story[id]}};
document.querySelector('#reduced').onchange=e=>{reduced=e.target.checked;draw(f)};
document.querySelector('#downloadBrief').onclick=()=>{const blob=new Blob([JSON.stringify({status:'approved-opening-v1',...story,modelLabel:'Base 1',audio:'silent',sequence:['opening','match-zoom','prepare']},null,2)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=story.id+'-opening-brief.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};
if(location.search.includes('capture=1'))document.body.classList.add('capture');
if(!reduced&&!location.search.includes('capture=1')){const lenis=new Lenis({smoothWheel:true,duration:.7});gsap.ticker.add(t=>lenis.raf(t*1000));gsap.ticker.lagSmoothing(0)}
window.Preview={ready:false,draw,apply,stories:defaults.stories,setReduced:v=>{reduced=v;draw(f)},frameCount:TOTAL,fps:FPS,canvas,readyPromise:ready};
})();
