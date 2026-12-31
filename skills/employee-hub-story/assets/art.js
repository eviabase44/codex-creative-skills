// All coordinates use a 1080 × 1350 artboard. No remote fonts, photos or HTML.
function renderArt(canvas, page, number, total, phase = 0) {
  const c = canvas.getContext('2d',{willReadFrequently:true});
  c.setTransform(canvas.width / 1080,0,0,canvas.height / 1350,0,0);
  c.lineJoin='round'; c.lineCap='round';
  const ink='#211e1a', paper='#fff9ed', red='#dd2c1c', bright='#ff4835', gold='#ffca54';
  const dark=page.kind==='key', fg=dark?paper:ink, bg=dark?ink:paper;
  const tau=2*Math.PI, wave=.5-.5*Math.cos(tau*phase);
  function rect(x,y,w,h,color,r=0) {
    c.fillStyle=color; c.beginPath(); c.roundRect(x,y,w,h,r); c.fill();
  }
  function oval(x,y,w,h,color){
    c.fillStyle=color; c.beginPath(); c.ellipse(x,y,w,h,0,0,tau); c.fill();
  }
  function line(p,color,w=5) {
    c.strokeStyle=color; c.lineWidth=w; c.beginPath(); c.moveTo(...p[0]);
    p.slice(1).forEach(pt=>c.lineTo(...pt)); c.stroke();
  }
  function font(size,face='title') {
    c.font = face==='text' ? size+'px Arial, sans-serif' : face==='serif' ?
      'italic '+size+'px Georgia, serif' : '700 '+size+'px Arial, sans-serif';
    c.letterSpacing=face==='title' ? -size*.047+'px' : face==='small'? '2px' : '0px';
    c.textBaseline='middle';
  }
  function text(s,x,y,size,face,color=fg,align='left') {
    font(size,face); c.fillStyle=color; c.textAlign=align; c.fillText(s,x,y);
  }
  // Fit on complete words, and report copy that cannot fit at a readable size.
  function block(s,x,y,w,h,max,min,face='title',color=fg,anchor='top') {
    if(!s) return;
    const words=s.trim().split(/\s+/);
    for(let size=max;size>=min;size--) {
      font(size,face);
      const lines=[]; let row='', tooWide=false;
      for (const word of words) {
        if(c.measureText(word).width>w) {tooWide=true;break}
        const proposed = row?row+' '+word:word;
        if(c.measureText(proposed).width>w) {lines.push(row);row=word}
        else row=proposed;
      }
      if(tooWide)continue;
      if(row)lines.push(row);
      const step=size*(face==='text'?1.17:1.06), height=step*lines.length;
      if(height>h)continue;
      const top=y+(anchor==='bottom'?h-height:anchor==='center'?(h-height)/2:0);
      lines.forEach((v,i)=>text(v,x,top+step*(i+.51),size,face,color));
      return;
    }
    throw Error('Shorten the text on page '+number+' or split it over more lines for readable type.');
  }
  function lamp() {
    // A red enamel mushroom lamp. The stem, highlight, cable and beam share an axis.
    c.beginPath(); c.moveTo(43,159); c.bezierCurveTo(180,116,141,213,240,179);
    c.strokeStyle=ink; c.lineWidth=5; c.stroke();
    oval(9,172,154,19,'#ead8b7');
    c.fillStyle='rgb(255 '+(235-27*wave)+' '+(184-78*wave)+')';
    c.beginPath();c.moveTo(-129,-4);c.lineTo(-199-24*wave,146);c.quadraticCurveTo(0,179,199+24*wave,146);c.lineTo(129,-4);c.fill();
    oval(0,161,103,18,'#a51f13');
    rect(-103,145,206,17,red,5);oval(0,145,103,16,bright);
    rect(-26,-20,52,166,red);rect(-17,-19,8,160,'#ff6e50');oval(0,144,26,5,red);
    oval(0,-5,165,24,'#911c15');oval(0,-5,149,16,gold);
    oval(0,-4,34,36,'#ffab35');oval(0,-8,33,35,paper);
    c.fillStyle=red;c.beginPath();c.arc(0,-10,165,Math.PI,tau);c.lineTo(165,-5);c.lineTo(-165,-5);c.fill();
    c.beginPath();c.ellipse(-15,-10,143,161,0,Math.PI,Math.PI*1.68);c.strokeStyle=bright;c.lineWidth=8;c.stroke();
    c.beginPath();c.arc(0,-8,127,3.62,4.05);c.strokeStyle='#ffd2af';c.lineWidth=12;c.stroke();
    rect(-165,-13,330,10,'#b82013',4);
    line([[101,4],[101,60+6*wave]],ink,3);oval(101,65+6*wave,7,10,ink);
  }
  function illustration(motif,x,y,scale) {
    c.save();c.translate(x,y);c.scale(scale,scale);
    if (motif==='lamp') lamp();
    else if(motif==='time') {
      oval(0,0,164,164,red);oval(0,0,145,145,paper);
      for(let i=0;i<12;i++){line([[0,-119],[0,-132]],ink,5);c.rotate(tau/12)}
      c.rotate(Math.PI*wave/3);line([[0,-103],[0,0],[62,-34]],ink,14); oval(0,0,14,14,red);
    } else if (motif==='voice') {
      for(let i=-9;i<=9;i++){
        const h=15+Math.cos(i*1.24+tau*phase)**2*(130-10*Math.abs(i));
        rect(i*22-7,-h,14,2*h,Math.abs(i)<4?red:ink,7)
      }
    } else if(motif==='path') {
      line([[-188,117],[-94,117],[-94,-16],[5,-16],[5,-120],[185,-120]],ink,15);
      for(const [px,py] of [[-188,117],[-94,-16],[5,-120]])oval(px,py,24,24,red);
      line([[140,-165],[185,-120],[140,-75]],red,18); oval(40+71*wave,-120,16,16,gold);
    } else if(motif==='screen') {
      rect(-194,-134,388,268,ink,24);rect(-182,-82,364,202,paper,14);
      for(let i=0;i<3;i++)oval(-163+25*i,-107,7,7,i?paper:red);
      rect(-148,-46,118,130,red,9); for(let i=0;i<3;i++) rect(-5,-45+i*34,145-i*23,12,ink);
      c.translate(56-wave*52,40-wave*16);
      const pointer=new Path2D('M0 0 L30 127 L53 88 L102 88 Z');
      c.fillStyle=gold;c.fill(pointer);c.strokeStyle=ink;c.lineWidth=7;c.stroke(pointer);
    } else if(motif==='pen') {
      rect(-133,-166,266,332,ink,12);rect(-123,-156,246,312,paper,8);
      for(let i=0;i<5;i++)rect(-91,-102+i*42,171-i*9,12,ink);
      c.translate(wave*45,-wave*12);c.rotate(.7);
      rect(35,-173,40,235,red,6);line([[55,69],[55,94]],ink,13);
    } else {
      // A quotation mark for a personal observation without a specific visual noun.
      for(const shift of [-91,91]){
        c.save(); c.translate(shift,10-14*wave);
        oval(-9,47,78,78,red);
        c.beginPath(); c.moveTo(-86,47);c.quadraticCurveTo(-88,-105,83,-134);
        c.lineTo(83,-82);c.quadraticCurveTo(10,-55,8,39);c.fillStyle=red;c.fill();c.restore();
      }
    }
    c.restore();
  }

  rect(0,0,1080,1350,bg);
  const label=page.kind==='option'?(page.context?page.context+'   /   ':'')+'OPTION   '+page.letter:page.kind==='key'?'THE REVEAL':
    page.kind==='cover'?'READ ALOUD':page.kind==='comparison'?(page.context?page.context+'   /   ':'')+'READ ALOUD':null;
  if(label || total>1){
    oval(91,81,13,13,dark?bright:red);
    text(label||'STORY',123,82,30,'small');
    if(total>1)text(String(number).padStart(2,'0')+'   /   '+String(total).padStart(2,'0'),1003,82,30,'small',fg,'right');
    line([[78,133],[1002,133]],fg,3);
  }
  if(page.kind==='cover') {
    block(page.title,74,181,932,310,148,55);
    illustration(page.motif,520,744,1.26);
    block(page.note,78,1038,914,248,55,36,'text',fg,'center');
  } else if(page.kind==='option') {
    text(page.letter,65,396,426,'title',red);
    illustration(page.motif,753,388,.93);
    line([[78,641],[1002,641]],fg,3);
    block('“'+page.title+'”',74,699,925,569,85,42,'title',fg,'center');
  } else if(page.kind==='key') {
    block(page.title,72,206,925,325,143,52);
    const step=622/page.key.length;
    page.key.forEach((k,i)=>{
      const top=602+i*step;
      line([[78,top],[1002,top]],'#675f56',2);
      text(k.letter,78,top+step/2,85,'title',bright);
      block(k.text,225,top,765,step,84,40,'title',fg,'center');
    });
  } else if(page.kind==='comparison') {
    block(page.title,75,159,625,252,77,39,'title',fg,'center');
    illustration(page.motif,847,282,.59);
    const step=841/page.options.length;
    page.options.forEach((o,i)=>{
      const top=444+step*i;
      line([[78,top],[1002,top]],ink,3);
      text(o.letter,76,top+step/2,79,'title',red);
      block('“'+o.text+'”',187,top+16,818,step-32,page.options.length===4?47:58,36,'title',ink,'center');
    });
  } else {
    block(page.title,76,total>1?183:78,925,total>1?423:528,120,41,'title',ink,'center');
    illustration(page.motif,520,page.note?821:918,page.note?1.04:1.36);
    block(page.note,77,1058,918,229,54,36,'text',ink,'center');
  }
}
