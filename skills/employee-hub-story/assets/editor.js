;(function() {
  const get = id => document.getElementById(id);
  const {text, platform, post} = JSON.parse(get('input').textContent);
  const story=get('story'), target=get('platform'), preview=get('preview'), status=get('status');
  const choices=Array.from(document.querySelectorAll('[data-format]'));
  const labels={image:'Image',carousel:'Carousel',gif:'GIF',video:'Video'};
  let plan, format, frames, at=0, secs=0, t=0, playing=false, raf, busy=false;
  let moving=false, pngSet=false, ext, valid;
  story.value=text; target.value=platform;
  if(post) {
    get('suggestion').hidden=false;
    get('post').value=post;
    get('copy').onclick=async()=>{
      try{await navigator.clipboard.writeText(get('post').value); get('copy').textContent='Copied'}
      catch{get('post').select();get('copy').textContent='Selected for copying'}
      setTimeout(()=>get('copy').textContent='Copy post',1700);
    };
  }
  function stop(){
    cancelAnimationFrame(raf); playing=false; get('play').textContent='Play';
  }
  function paint(canvas,i=at,phase=0){
    renderArt(canvas,frames[i],i+1,frames.length,phase);
    return canvas;
  }
  function motion(canvas,time){
    let i=0;
    if(format==='video')while(i<frames.length-1 && time>=plan.durations[i])time-=plan.durations[i++];
    paint(canvas,i,time/(format==='video'?plan.durations[i]:secs));
    if(canvas===preview) describe(frames[i]);
    if(canvas===preview) get('counter').textContent = (format==='video'?'Scene '+(i+1)+' of '+frames.length:'Loop')+' · '+Math.ceil(secs)+' s';
    return canvas;
  }
  function play(){
    if(playing)return stop();
    if(t>=secs)t=0;
    const start=performance.now()-t*1000; playing=true; get('play').textContent='Pause';
    function tick(now){
      t=Math.max(0,(now-start)/1000);
      if(format==='gif')t%=secs;
      motion(preview,Math.min(secs,t));
      if(t>=secs)return stop();
      raf=requestAnimationFrame(tick);
    }
    raf=requestAnimationFrame(tick);
  }
  function describe(page){
    preview.setAttribute('aria-label', [page?.context, page?.letter, page?.title,page?.note,...(page?.options||page?.key||[]).map(o=>o.letter+' '+o.text)].filter(Boolean).join(' '));
  }
  function show() {
    stop(); t=0;
    const page=frames[at];
    const count=frames.length;
    get('prev').hidden=get('next').hidden=moving||count<=1;
    get('prev').disabled=!at; get('next').disabled=at===count-1;
    get('play').hidden=!moving;get('play').disabled=!valid;
    get('counter').textContent=count>1?'Page '+(at+1)+' of '+count:'Single image';
    describe(page);
    if(page) {
      if(moving)motion(preview,0);else paint(preview);
    }else preview.getContext('2d').clearRect(0,0,1080,1350);
    get('save').textContent=pngSet?'Download image '+(at+1)+' of '+count+' · PNG':'Download '+(ext==='pdf'?'carousel · PDF':ext.toUpperCase());
  }
  function canvas(width) {
    const el=document.createElement('canvas'); el.width=width;el.height=width*1.25;return el;
  }
  function refresh(manual) {
    stop(); at=0; valid=false;
    plan=planStory(story.value,target.value); format=manual||plan.format;
    moving=format==='gif'||format==='video';
    pngSet=format==='carousel'&&target.value==='x';
    ext=pngSet?'png':{carousel:'pdf',image:'png',gif:'gif',video:'mp4'}[format];
    frames=!story.value.trim()?[]:format==='carousel'||format==='video'?plan.pages:[plan.poster];
    if(pngSet && plan.poster.kind==='comparison')frames=plan.pages.filter(p=>p.kind==='option');
    secs=format==='gif'?5:plan.durations.reduce((a,b)=>a+b,0);
    for(const b of choices)b.setAttribute('aria-pressed',String(b.dataset.format===format));
    get('reason').textContent='Suggested '+labels[plan.format].toLowerCase()+' · '+plan.reason;
    try {
      if(!frames.length)throw Error('Enter a story to make a visual.');
      if(pngSet&&frames.length>4)throw Error('For X, reduce the set to four pages or choose a video.');
      if(format==='carousel'&&frames.length<2)throw Error('Add a second sentence or choose a single image.');
      if(frames.length>24 || (format==='video'&&secs>120))throw Error('Shorten the sequence for a compact export.');
      const test=canvas(1080);
      frames.forEach((_,i)=>paint(test,i));
      valid=true; show();
      status.textContent=(format==='gif'?'600 × 750':'1080 × 1350')+(pngSet?' · Save each page separately':format==='video'?' · Silent video':'')+' · Nothing posts automatically';
    }catch(error){
      valid=false;
      preview.getContext('2d').clearRect(0,0,1080,1350);
      preview.setAttribute('aria-label','No preview');
      for(const id of ['prev','next','play'])get(id).hidden=true;
      get('counter').textContent='Edit your story'; get('save').textContent='Download';
      status.textContent=error.message;
    }
    get('save').disabled=!valid;
  }
  async function save(){
    if(busy||!valid)return;
    stop(); busy=true;
    for(const control of document.querySelectorAll('button,textarea,select'))control.disabled=true;
    const progress=p=>status.textContent='Preparing '+ext.toUpperCase()+' · '+Math.round(p*100)+'%';
    try{
      progress(0);
      const frame=canvas(ext==='gif'?600:1080);
      const blob=ext==='pdf'?await storyExports.pdf(frames.map((_,i)=>paint(canvas(1080),i))):
        ext==='png'?await new Promise(resolve=>paint(frame).toBlob(resolve,'image/png')):
        await storyExports[ext](s=>motion(frame,s),secs,progress);
      if(!blob?.size)throw Error('This browser could not write the file.');
      const a=document.createElement('a');
      a.href=URL.createObjectURL(blob);
      a.download='story-'+target.value+(pngSet?'-'+(at+1):'')+'.'+ext;
      document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),60000);
      status.textContent=ext.toUpperCase()+' prepared · '+Math.ceil(blob.size/1024)+' KB · Check your downloads';
    }catch(error){status.textContent=error.message}
    finally{
      busy=false;
      for(const control of document.querySelectorAll('button,textarea,select'))control.disabled=false;
      show();
    }
  }
  story.oninput=target.onchange=()=>refresh();
  get('reset').onclick=()=>{story.value=text;target.value=platform;refresh()};
  choices.forEach(b=>b.onclick=()=>refresh(b.dataset.format));
  get('prev').onclick=()=>{if(at>0){at--;show()}};
  get('next').onclick=()=>{if(at<frames.length-1){at++;show()}};
  let start;
  preview.addEventListener('touchstart',e=>{start=e.touches.length===1?e.touches[0]:null},{passive:true});
  preview.addEventListener('touchend',e=>{
    if(!start||!valid||moving||busy)return;
    const dx=e.changedTouches[0].clientX-start.clientX;
    if(Math.abs(dx)>48 && Math.abs(dx)>Math.abs(e.changedTouches[0].clientY-start.clientY)*2)
      get(dx<0?'next':'prev').click();
    start=null;
  },{passive:true});
  get('play').onclick=play;get('save').onclick=save;
  refresh();
})();
