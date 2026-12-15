/* Source-indexed, deterministic UI reconstruction. No source image pixels in output. */
window.PromptCapture=(()=>{
const FPS=12,BG='#FAF9F7',INK='#0F0F0F',ACCENT='#FF6A00';
const modules={
 greeting:{name:'Greeting + typing',frames:21,ref:'cook',start:8.04,nativeFPS:25,sourceFrames:44,detail:'Locked wide · type finish · cursor approaches send'},
 send:{name:'Send cut-in',frames:11,ref:'cook',start:9.8,nativeFPS:25,sourceFrames:22,detail:'Hard cut to 1.87× · static crop · tooltip · click'},
 build:{name:'Build activity',frames:25,ref:'cook',start:13.28,nativeFPS:25,sourceFrames:52,detail:'Animated Base44 preloader · blinking terminal · symbol swap · app reveal'},
 code:{name:'Actual demo code',frames:24,ref:null,detail:'Custom code insert · real booking logic from included app'},
 macro:{name:'Oversized typing',frames:22,ref:'books',start:17.958333,nativeFPS:24,sourceFrames:44,detail:'Extreme closeup · letters track left as caret advances'},
 files:{name:'Code & file details',frames:5,ref:'books',start:20.666667,nativeFPS:24,sourceFrames:10,detail:'Active line advances · list scrolls upward'},
 screen:{name:'Screen closeup',frames:12,ref:'chess',start:20.6,nativeFPS:25,sourceFrames:25,detail:'Static tight crop · type finish · black caret'}
};
const defaults={version:2,name:'Alex',appName:'Studio Grove',device:'desktop',prompt:'Build a Pilates studio app with class bookings, attendance and monthly invoices.',followup:'Add monthly invoices',macro:['Build a studio app for my','Pilates classes. Let members','book a class'],suggestions:['Add booking calendar','Build monthly invoices'],features:['Class bookings and live availability','Attendance for every session','Monthly invoices from bookings'],files:['components/StudioHeader','components/ClassList','data/classes.json','lib/book-class.js','lib/create-invoice.js','data/bookings.json'],sequence:Object.keys(modules)};
const calibration={...defaults,name:'Zack',prompt:'Build a website for my cooking classes, I’m a private chef specializing in Italian food',followup:'Add a recipe section',macro:['based on this stack of','books. The stack should','work like a 3D'],suggestions:['Add booking calendar','Build recipe feature'],files:['components/hero/Geometry','components/hero/Book Info','Book.jpg','library/book-catalog','lib/book-collection','limited edition books.jpg','Book Cover']};
defaults.storyId='demo-studio-grove';defaults.storyApp=window.STORY_APP||null;
let brief=structuredClone(defaults),ctx,commands=[],capturing=false,figmaCard,cursorArrow,cursorHand,preloaderFrame,storyFrames={},loadedStory=null;
function storyMatches(data=brief){return !!data.storyApp&&data.storyApp.builder==='app-design-library'&&data.storyApp.storyId===data.storyId&&data.storyApp.appName===data.appName;}
async function loadStory(data){if(!storyMatches(data))return;const key=JSON.stringify(data.storyApp.stages);if(key===loadedStory)return;const next={};for(const [stage,src]of Object.entries(data.storyApp.stages)){const im=new Image();im.src=src;await im.decode();next[stage]=im;}storyFrames=next;loadedStory=key;}
const ready=Promise.all([...['400','500','600'].map(w=>document.fonts.load(w+' 28px Geist')),...['400','500','600'].map(w=>document.fonts.load(w+' 78px Dazzed')),document.fonts.load('400 35px \"JetBrains Mono\"')]).then(async()=>{cursorArrow=new Image();cursorArrow.src='assets/cursor-arrow-tahoe.svg';cursorHand=new Image();cursorHand.src='assets/cursor-hand-tahoe.svg';preloaderFrame=new Image();preloaderFrame.src='assets/preloader-frame.svg';await Promise.all([cursorArrow.decode(),cursorHand.decode(),preloaderFrame.decode(),loadStory(brief)]);if(location.protocol!=='file:'){try{figmaCard=new Image();figmaCard.src='assets/figma-prompt-card.svg';await figmaCard.decode()}catch{figmaCard=null}}});
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
function record(o){if(capturing){const m=ctx.getTransform();commands.push({...o,matrix:[m.a,m.b,m.c,m.d,m.e,m.f],opacity:ctx.globalAlpha});}}
function box(x,y,w,h,r=0,fill=BG,stroke=null,lw=1){ctx.beginPath();ctx.roundRect(x,y,w,h,r);if(fill){ctx.fillStyle=fill;ctx.fill()}if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=lw;ctx.stroke()}record({kind:'rect',x,y,w,h,r,fill,stroke,lw});}
function text(s,x,y,size=28,weight=400,color=INK,align='left',family='Geist'){if([78,71,66,59,36,35].includes(size)&&family==='Geist'&&weight>=500){family='Dazzed';weight=600;}ctx.font=`${weight} ${size}px ${family}`;ctx.letterSpacing=family==='Dazzed'?(-.03*size)+'px':'0px';ctx.textAlign=align;ctx.textBaseline='alphabetic';ctx.fillStyle=color;ctx.fillText(s,x,y);const width=ctx.measureText(s).width;record({kind:'text',s,x:x-(align==='center'?width/2:align==='right'?width:0),y:y-size*.78,size,weight,color,family,w:width});return width;}
function line(x,y,xx,yy,color=INK,width=2){ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(xx,yy);ctx.strokeStyle=color;ctx.lineWidth=width;ctx.lineCap='round';ctx.stroke();record({kind:'line',x,y,xx,yy,color,width});}
function path(d,x,y,s=1,fill=null,stroke=INK,width=2){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const p=new Path2D(d);if(fill){ctx.fillStyle=fill;ctx.fill(p)}if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=width;ctx.lineJoin='round';ctx.lineCap='round';ctx.stroke(p)}record({kind:'path',d,fill,stroke,width});ctx.restore();}
const chevron='M0 0 L5 5 L10 0',mic='M8 0 C5 0 5 3 5 5 L5 10 C5 14 11 14 11 10 L11 5 C11 2 11 0 8 0 M1 9 C1 20 15 20 15 9 M8 18 L8 22 M4 22 L12 22';
function baseMark(x,y,size){
 path('M205.838 180C207.164 180 208.436 180.527 209.374 181.464L215.259 187.35C216.643 188.734 216.828 190.919 215.645 192.478C193.731 221.352 159.044 240 120 240C80.908 240 46.182 221.307 24.273 192.372C23.092 190.813 23.279 188.63 24.661 187.247L30.445 181.464C31.382 180.527 32.654 180 33.98 180L205.838 180Z M120 0C186.274 0 240 53.726 240 120C240 124.349 239.767 128.643 239.315 132.872C239.174 134.2 238.566 135.433 237.621 136.378L225.757 148.243C224.632 149.368 223.106 150 221.515 150L18.485 150C16.894 150 15.368 149.368 14.243 148.243L2.378 136.378C1.433 135.433 0.825 134.2 0.684 132.872C0.232 128.643 0 124.349 0 120C0 53.726 53.726 0 120 0Z',x,y,size/240,'#000000',null);
}
function caret(x,y,h=30,orange=false){box(x,y,orange?Math.max(3,h*.055):2,h,0,orange?ACCENT:INK)}
function cursor(x,y,scale=1,hand=false){const asset=hand?cursorHand:cursorArrow;if(!asset)return;const factor=1.6*scale;ctx.drawImage(asset,x-(hand?6:2)*factor,y-2*factor,asset.naturalWidth*factor,asset.naturalHeight*factor);record({kind:'asset',asset:hand?'cursor-hand-tahoe.svg':'cursor-arrow-tahoe.svg',x:x-(hand?6:2)*factor,y:y-2*factor,w:asset.naturalWidth*factor,h:asset.naturalHeight*factor});}
function tap(x,y,t){if(t<0||t>.33)return;const p=t/.33;ctx.save();ctx.globalAlpha=(1-p)*.75;ctx.beginPath();ctx.arc(x,y,24+28*p,0,Math.PI*2);ctx.fillStyle='#FFFFFF';ctx.fill();ctx.strokeStyle='#0F0F0F';ctx.lineWidth=3;ctx.stroke();ctx.restore();}

function typed(s,t,d,initial){const events=[0,.04,.13,.20,.26,.36,.43,.51,.59,.72,.77,.89,.98,1.08];const count=initial+events.filter(e=>t>=e*d/1.2).length;return s.slice(0,Math.min(s.length,count));}
function wrap(s,max,size=25){ctx.font=`400 ${size}px Geist`;const words=s.split(' '),rows=[''];for(const word of words){const i=rows.length-1,n=rows[i]?(rows[i]+' '+word):word;if(ctx.measureText(n).width>max&&rows[i])rows.push(word);else rows[i]=n;}return rows;}
function toolbar(x,y,w,mode='plain',press=false){
 line(x+46,y+24,x+46,y+38);line(x+39,y+31,x+53,y+31);
 if(mode==='plain')line(x+90,y+16,x+90,y+46,'#D9DDDA',1.3);
 else{box(x+108,y+10,177,46,23,null,'#C4C9C2',1);}
 baseMark(x+124,y+19,24);text('Base 1',x+158,y+39,22,500);path(chevron,x+254,y+28,1,null,INK,2.2);
 const bx=x+w-250;text('Build',bx,y+39,22,500);path(chevron,bx+67,y+28,1,null,INK,2.2);
 path(mic,x+w-120,y+20,.9,null,INK,2.3);
 box(x+w-75,y+4,55,55,10,press?'#E5571A':'#FF773C');path('M0 10 L0 -4 M-5 1 L0 -4 L5 1',x+w-47,y+31,1,null,INK,2.7);
}
function promptCard(t,all,showCursor=true){
 if(figmaCard&&!capturing){ctx.drawImage(figmaCard,368,557,1184,198);box(384,675,1150,62,0,'#FFFFFF');toolbar(368,675,1184);}else{box(368,557,1184,198,14,'#FFFFFF');toolbar(368,675,1184);}
 const shown=all?brief.prompt:typed(brief.prompt,t,1.28,Math.max(0,brief.prompt.length-14));
 const rows=wrap(shown,1118);rows.forEach((s,i)=>{const w=text(s,402,611+i*34,25);if(i===rows.length-1&&showCursor&&t<1.35)caret(403+w,584+i*34,32)});
}
function greeting(t,send=false){
 ctx.save();if(send){ctx.translate(-1458,-542);ctx.scale(1.873,1.873)}
 const name='Hi '+brief.name;ctx.font='600 78px Dazzed';ctx.letterSpacing='-2.34px';const nw=ctx.measureText(name).width;const dw=ctx.measureText('.').width;const left=960-(nw+dw)/2;text(name,left,372,78,600);text('.',left+nw,372,78,600,ACCENT);
 text('What will you build next?',960,454,78,600,INK,'center');promptCard(t,send,!send);
 if(send){if(t>.58){box(1413,631,118,35,7,INK);text('Send ↵',1472,656,15,400,'#FFFFFF','center')}if(t>.79){box(1478,679,55,55,10,'#E5571A');path('M0 10 L0 -4 M-5 1 L0 -4 L5 1',1505,706,1,null,INK,2.7);}cursor(1480,726,.62,true)}
 else if(t>1.13){const p=clamp((t-1.13)/.51,0,1);cursor(1290+p*190,826-p*100,.78,p>.88)}ctx.restore();
}
function chip(s,x,y,w){box(x,y,w,68,10,null,'#CDD2CA',1.5);text(s,x+24,y+45,35)}
function angle(t){
 const drift=t>.84?Math.min(30,(t-.84)*34):0;
 ctx.save();ctx.transform(.935,-.34,.40,.93,470-drift,243);
 path('M8 31 C8 25 0 23 0 13 C0 -4 26 -4 26 13 C26 23 18 25 18 31 M8 37 L18 37 M10 43 L16 43',0,0,1.2,null,INK,2.7);text('Suggestions',66,45,45,400);
 chip(brief.suggestions[0],15,125,500);chip(brief.suggestions[1],540,125,570);
 box(4,230,1200,640,24,null,'#D4D8D0',1.4);
 const shown=typed(brief.followup,t,1.4,Math.max(1,brief.followup.length-13));
 const rows=wrap(shown,1095,52);rows.slice(0,2).forEach((s,i)=>{const w=text(s,43,374+i*69,52);if(i===Math.min(rows.length,2)-1&&t<1.5)caret(46+w,322+i*69,62)});
 ctx.save();ctx.translate(40,658);ctx.scale(1.65,1.65);toolbar(0,0,660,'pill');ctx.restore();ctx.restore();
}
function macro(t){
 const rows=brief.macro,full=rows[2];const start=Math.max(0,full.length-5),shown=typed(full,t,1.8,start);
 ctx.font='400 326px Geist';const width=ctx.measureText(shown).width;const last=1392-width;
 text(rows[0],last,182,326);text(rows[1],last,594,326);text(shown,last,1006,326);
 if(Math.floor(t*2.5)%2===0||t<1.15)caret(1403,759,290,true);
}
function fileIcon(x,y,opacity=1){ctx.save();ctx.globalAlpha*=opacity;path('M0 0 L27 0 L42 15 L42 53 L0 53 Z M27 0 L27 15 L42 15 M17 25 L11 32 L17 39 M25 25 L31 32 L25 39',x,y,1,null,INK,4);ctx.restore();}
function files(t,small=false){
 const native=Math.floor(t*24);let active=native<4?2:native<10?3:native<14?4:native<19?5:6;
 const values=[...brief.files,'components/InvoicePreview'];
 const scroll=Math.min(active,6)*172;
 values.forEach((f,i)=>{const y=522+i*172-scroll;ctx.save();ctx.globalAlpha=i===active?1:.31;fileIcon(277,y-30);const verb=i<active?'Wrote':i===active?'Writing':'Reading';const w=text(verb,385,y+22,62,500);const tw=(()=>{ctx.font='400 54px Geist';return ctx.measureText(f).width})();box(405+w,y-47,tw+34,98,28,'#E3DED8');text(f,422+w,y+18,54);ctx.restore()});
}
function screen(t){
 box(120,-125,1170,220,110,'#ECEAE6');box(1350,-125,1170,220,110,'#ECEAE6');
 text('Refine section spacing',200,18,88,400,'#767676');text(brief.suggestions[1],1430,18,88,400,'#767676');
 box(110,182,2200,1100,100,null,'#BFC5BB',2.3);
 const s=typed(brief.followup,t,.74,Math.max(0,brief.followup.length-8));
 const rows=wrap(s,1780,120);rows.forEach((row,i)=>{const w=text(row,249,376+i*150,120);if(i===rows.length-1&&(t<.7||Math.floor(t*2)%2===0))caret(251+w,280+i*150,116)});
 line(345,845,345,905,INK,8);line(315,875,375,875,INK,8);
 box(475,770,535,210,38,null,'#BFC5BB',5);box(1060,770,470,210,38,null,'#BFC5BB',5);
 baseMark(527,837,76);text('Base 1',638,910,86,500);path(chevron,925,861,3.2,null,INK,2.2);
 text('Build',1133,910,86,500);path(chevron,1412,861,3.8,null,INK,2.2);
}
function preloader(t){
 const x=1200,y=570,f=Math.floor(t*FPS+1e-6);ctx.save();ctx.globalAlpha=.45+.55*Math.min(1,t/.28);
 // Source F332–354: curved terminal, underscore on/off/on. F355–356:
 // official frame mark. Quantize its short hold to output frame 11 so
 // the 25→12 fps conversion does not accidentally omit the entire pose.
 if(f<11){
  path('M3 0 L20 0 Q23 0 23 3 C25 24 35 35 53 40 Q56 41 56 44 L56 52 Q56 55 53 56 C35 60 25 71 23 89 Q23 92 20 92 L3 92 Q0 92 1 88 C4 70 11 56 22 46 C11 36 4 22 1 4 Q0 0 3 0 Z',x-45,y-46,1,INK,null);
  if(t<.4||t>=.68)box(x+13,y+24,32,22,2,INK);
 }else if(preloaderFrame){ctx.drawImage(preloaderFrame,x-46,y-46,92,92);record({kind:'asset',asset:'preloader-frame.svg',x:x-46,y:y-46,w:92,h:92});}
 const spread=61+4*Math.min(1,t/.2);
 for(const [dx,dy]of [[-1,-1],[1,-1],[-1,1],[1,1]])box(x+dx*spread-3.5,y+dy*63-3.5,7,7,1,ACCENT);ctx.restore();
}
function appSpinner(t){
 const x=1200,y=570,r=14,a=(t-1.12)*Math.PI*5;ctx.save();
 ctx.strokeStyle='#D6DEE3';ctx.lineWidth=4;ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.stroke();
 const p1=[x+r*Math.cos(a),y+r*Math.sin(a)],p2=[x+r*Math.cos(a+1.7),y+r*Math.sin(a+1.7)];
 path(`M${p1[0]} ${p1[1]} A${r} ${r} 0 0 1 ${p2[0]} ${p2[1]}`,0,0,1,null,'#526B78',4);ctx.restore();
}
function build(t){
 box(0,0,1920,65,0,null,'#D6DBD3',1);line(480,65,480,1080,'#D6DBD3',1);text(brief.appName,42,43,22,500);
 text('Preview',930,43,20,500);text('Dashboard',1044,43,20);text('Edit',1188,43,20);text('Home⌄',1330,43,20);box(1740,12,146,42,9,ACCENT);text('Publish',1813,41,19,500,INK,'center');
 box(26,90,424,97,14,'#FFFFFF');wrap(brief.prompt,382,18).forEach((s,i)=>text(s,46,119+26*i,18));
 const plan=['I’ll build '+brief.appName+' with:',...brief.features.map(s=>'• '+s)];
 if(t>.16){const n=Math.min(plan.join('\n').length,Math.floor((t-.16)*135));let off=0;plan.forEach((s,i)=>{text(s.slice(0,Math.max(0,n-off)),30,238+i*32,17);off+=s.length+1})}
 if(t>.76){brief.files.slice(0,4).forEach((s,i)=>{text('✓',30,412+i*41,17,400,'#668368');text('Wrote',59,412+i*41,16);text(s,120,412+i*41,15)})}
 if(t<1.0||!storyMatches()){preloader(storyMatches()?t:t%1);}
 else if(t>=1.12){const stage=t<1.36?'chrome':t<1.64?'layout':'complete';const im=storyFrames[stage];if(im){ctx.drawImage(im,480,65,1440,1015);record({kind:'story-preview',stage,asset:brief.storyApp.stages[stage],x:480,y:65,w:1440,h:1015,prototype:brief.storyApp.prototype});}if(stage==='chrome')appSpinner(t);}
 box(22,881,434,169,14,'#FFFFFF');text('Make another change…',45,919,20,400,'#8A9185');ctx.save();ctx.translate(22,970);ctx.scale(.77,.77);toolbar(0,0,560);ctx.restore();
}
const defaultCode=`function bookClass(index) {\n  if (bookings.has(index)) return;\n  if (classes[index].seats < 1) return;\n  bookings.add(index);\n  classes[index].seats -= 1;\n  render();\n}`;
function code(t){text('Writing',275,181,49,500);box(484,126,626,76,18,'#E3DED8');text(brief.files[3]||'lib/book-class.js',508,178,42);line(275,239,1660,239,'#C6CCC1',1);const rows=(brief.code||defaultCode).split('\n'),n=Math.floor(8+t*85);let k=0;rows.forEach((s,i)=>{text(String(i+1).padStart(2,'0'),276,327+i*78,26,400,'#92998C','left','JetBrains Mono');const cur=s.slice(0,Math.max(0,n-k));text(cur,360,327+i*78,35,400,INK,'left','JetBrains Mono');k+=s.length+1});}
function mobileCode(t){
 text('Writing',64,176,78,600);box(64,230,952,104,22,'#E3DED8');text(brief.files[3]||'lib/book-class.js',92,300,54);line(64,389,1016,389,'#C6CCC1',2);
 const rows=(brief.code||defaultCode).split('\n'),limit=Math.floor(8+t*85);let used=0,y=518;
 rows.forEach((row,i)=>{const chunks=[];let remain=row;while(remain.length>32){let cut=remain.lastIndexOf(' ',32);if(cut<12)cut=32;chunks.push(remain.slice(0,cut));remain='    '+remain.slice(cut).trimStart();}chunks.push(remain);let local=0;chunks.forEach((part,j)=>{if(j===0)text(String(i+1).padStart(2,'0'),64,y,28,400,'#92998C','left','JetBrains Mono');const shown=part.slice(0,Math.max(0,limit-used-local));text(shown,156,y,46,400,INK,'left','JetBrains Mono');local+=part.length;y+=138;});used+=row.length+1;});
}
function mobileBuild(t){
 if(t>=1.64&&storyMatches()&&storyFrames.mobileComplete){ctx.drawImage(storyFrames.mobileComplete,0,0,1080,1920);record({kind:'story-preview',stage:'mobileComplete',asset:brief.storyApp.stages.mobileComplete,x:0,y:0,w:1080,h:1920,prototype:brief.storyApp.prototype});return;}
 text(brief.appName,56,115,49,600);line(0,166,1080,166,'#D6DBD3',2);
 box(52,216,976,254,28,'#FFFFFF');wrap(brief.prompt,880,38).forEach((s,i)=>text(s,92,283+i*54,38));
 const plan=['I’ll build '+brief.appName+' with:',...brief.features];let off=0;const n=Math.max(0,Math.floor((t-.16)*135));
 plan.forEach((s,i)=>{wrap(s.slice(0,Math.max(0,n-off)),900,36).forEach((r,j)=>text(r,58,590+i*96+j*45,36));off+=s.length+1;});
 if(t>.76)brief.files.slice(0,4).forEach((s,i)=>{text('✓',58,1050+i*86,34,400,'#668368');text('Wrote',116,1050+i*86,32);text(s,250,1050+i*86,29)});
 box(42,1562,996,302,28,'#FFFFFF');text('Make another change…',82,1630,36,400,'#8A9185');ctx.save();ctx.translate(58,1758);ctx.scale(1.35,1.35);toolbar(0,0,710);ctx.restore();
}
function mobile(id,t){
 // Format adaptation: preserves type treatment and timing, composes for 9:16.
 if(id==='greeting'||id==='send'){
 const close=id==='send';ctx.save();if(close){ctx.translate(-740,-500);ctx.scale(1.73,1.73)}
 text('Hi '+brief.name+'.',540,530,71,600,INK,'center');text('What will you',540,617,66,600,INK,'center');text('build next?',540,695,66,600,INK,'center');
 box(80,845,920,390,24,'#FFFFFF');const shown=close?brief.prompt:typed(brief.prompt,t,1.28,brief.prompt.length-14);wrap(shown,830,37).forEach((s,i)=>text(s,122,912+i*53,37));ctx.save();ctx.translate(80,1127);ctx.scale(1.05,1.05);toolbar(0,0,876);ctx.restore();if(close)tap(950,1162,t-.58);ctx.restore();
 }else if(id==='macro'){ctx.save();ctx.translate(-470,180);ctx.scale(.93,.93);macro(t);ctx.restore()}
 else if(id==='angle'){ctx.save();ctx.translate(-340,470);ctx.scale(.9,.9);angle(t);ctx.restore()}
 else if(id==='screen'){ctx.save();ctx.translate(-20,520);ctx.scale(.6,.6);screen(t);ctx.restore()}
 else if(id==='files'){ctx.save();ctx.translate(-190,480);ctx.scale(.72,.72);files(t);ctx.restore()}
 else if(id==='code'){mobileCode(t)}
 else{mobileBuild(t)}
}
const draws={greeting:t=>greeting(t),send:t=>greeting(t,true),macro,files,screen,build,code};
function draw(canvas,id,t=0,options={}){ctx=canvas.getContext('2d');const isMobile=brief.device==='mobile';const w=isMobile?1080:1920,h=isMobile?1920:1080;canvas.width=w;canvas.height=h;ctx.fillStyle=BG;ctx.fillRect(0,0,w,h);commands=[];capturing=!!options.record;if(isMobile)mobile(id,t);else draws[id](t);capturing=false;return commands;}
function configure(data){brief={...structuredClone(defaults),...structuredClone(data)};brief.sequence=brief.sequence.filter(x=>modules[x]);return brief;}
function totalFrames(){return brief.sequence.reduce((n,id)=>n+modules[id].frames,0)}
function atFrame(frame){let f=clamp(Math.floor(frame),0,totalFrames()-1);for(let i=0;i<brief.sequence.length;i++){const id=brief.sequence[i];if(f<modules[id].frames)return {id,index:i,frame:f,time:f/FPS};f-=modules[id].frames}return {id:'greeting',index:0,frame:0,time:0};}
function render(canvas,frame){const state=atFrame(frame);draw(canvas,state.id,state.time);return state;}
return {FPS,BG,INK,ACCENT,modules,defaults,calibration,ready,draw,configure,totalFrames,atFrame,render,loadStory,storyMatches,getBrief:()=>structuredClone(brief),defaultCode};
})();
