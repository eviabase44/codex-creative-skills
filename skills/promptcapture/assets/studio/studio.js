(() => {
  'use strict';
  const $=id=>document.getElementById(id), E=window.TypingEngine;
  const icons={
    claude:'<path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/>',
    bulb:'<path d="M9 18h6M10 22h4M8 14c0-2-3-3.2-3-6a7 7 0 0 1 14 0c0 2.8-3 4-3 6"/>',
    plus:'<path d="M12 5v14M5 12h14"/>',
    gauge:'<path d="M2 17a10 10 0 0 1 20 0M12 16l5-1.5M10 17h4"/>',
    chevron:'<path d="m6 9 6 6 6-6"/>',
    more:'<circle cx="5" cy="12" r="1.4" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.4" fill="currentColor" stroke="none"/><circle cx="19" cy="12" r="1.4" fill="currentColor" stroke="none"/>',
    mic:'<rect x="8.5" y="2.5" width="7" height="12" rx="3.5"/><path d="M5 10v2a7 7 0 0 0 14 0v-2M12 19v3M9 22h6"/>',
    send:'<path d="m3 9 18-6-6 18-4-8-8-4ZM11 13l5-5"/>',
    check:'<path d="m5 12 4 4L19 6"/>',
    spark:'<path d="M12 2 9 9 2 12l7 3 3 7 3-7 7-3-7-3Z"/>',
    openai:'<path d="M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998v2.9994l-2.5974 1.4997-2.6067-1.4997Z"/>'
  };
  const svg=name=>`<svg viewBox="0 0 24 24" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" ${['openai','claude'].includes(name)?`style="fill:${name==='claude'?'#c96b4d':'currentColor'};stroke:none"`:'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'}>${icons[name]||icons.spark}</svg>`;
  document.querySelectorAll('[data-icon]').forEach(el=>el.innerHTML=svg(el.dataset.icon));
  const params=new URLSearchParams(location.search), capture=params.has('capture');
  let clean=capture||params.has('clean'), videoFrame=false, timeline, config, position=0, running=false, playback=false, raf, startTime, menuOwner=null, attachmentNames=[];
  let toastTimer, persistTimer, apiAvailable=false, exporting=false, playSerial=0;
  const soundPlayer=window.PromptCaptureSound.createPlayer();
  document.body.classList.toggle('capture',capture);
  document.body.classList.toggle('clean',clean&&!capture);
  const getPath=(obj,path)=>path.split('.').reduce((o,k)=>o?.[k],obj);
  const setPath=(obj,path,value)=>{const parts=path.split('.');let o=obj;for(const k of parts.slice(0,-1))o=o[k];o[parts.at(-1)]=value;};
  const fmt=ms=>{const cs=Math.floor(ms/10);return `${String(Math.floor(cs/6000)).padStart(2,'0')}:${String(Math.floor(cs/100)%60).padStart(2,'0')}.${String(cs%100).padStart(2,'0')}`;};
  function toast(text){if(capture)return;$('toast').textContent=text;$('toast').hidden=false;clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('toast').hidden=true,3200);}
  function persist(){if(capture)return;clearTimeout(persistTimer);persistTimer=setTimeout(()=>{try{localStorage.setItem('promptcapture:v1',JSON.stringify(config));$('saveStatus').textContent='Saved on this device';}catch{$('saveStatus').textContent='Save take to keep your changes';}},250);}
  const fields=()=>document.querySelectorAll('[data-field]');
  const visibilityLabels={branding:'Base44 logo',attachment:'Attachment button',reasoning:'Reasoning control',mode:'Mode selector',more:'More options',microphone:'Microphone',send:'Send button'};
  Object.entries(visibilityLabels).forEach(([key,label])=>{const wrap=document.createElement('label');wrap.className='toggle';const inp=document.createElement('input');inp.type='checkbox';inp.dataset.field='visibility.'+key;wrap.append(inp,document.createTextNode(label));$('visibilityFields').append(wrap);});
  function syncFields(){fields().forEach(el=>{const val=getPath(config,el.dataset.field);if(el.type==='checkbox')el.checked=val;else el.value=el.hasAttribute('data-list')?val.join('\n'):val;});$('stepsEditor').value=config.steps.length?JSON.stringify(config.steps,null,2):''; $('stepsStatus').textContent=config.steps.length?`${config.steps.length} scripted actions active`:'Simple sequence active';}
  function geometry(){const a=config.appearance,r=config.canvas.width/config.canvas.height;const logicalW=config.canvas.layout==='responsive'?(r<.8?560:r<1.2?800:1088):1088;return {logicalW,x:a.cardX,y:a.cardY,width:a.cardWidth*(logicalW-50)/1038};}
  function styles(){
    const a=config.appearance;
    const g=geometry();
    const vars={background:a.background,surface:a.surface,text:a.text,muted:a.muted,border:a.border,accent:a.accent,'font-size':a.fontSize+'px',radius:a.radius+'px','card-x':a.cardX+'px','card-y':a.cardY+'px','card-width':a.cardWidth+'px','card-height':a.cardMinHeight+'px',padding:a.padding+'px','button-size':a.buttonSize+'px',shadow:a.shadow?'0 7px 24px #3a302014':'none'};
    Object.entries(vars).forEach(([k,v])=>document.documentElement.style.setProperty('--'+k,v));
    document.documentElement.style.setProperty('--card-width',g.width+'px');
    document.documentElement.style.setProperty('--scene-font',config.font);
    $('composer').classList.toggle('narrow',g.width<780);
    $('base44Logo').style.width=config.branding.width+'px';
    $('brandHeading').style.left=(g.x+6)+'px';
    $('tabHint').textContent=config.tabLabel;$('placeholder').textContent=config.placeholder;
    $('brandHeading').hidden=!config.visibility.branding;
    for(const [key,id]of Object.entries({attachment:'attachBtn',reasoning:'reasoningBtn',mode:'modeBtn',more:'moreBtn',microphone:'micBtn',send:'sendBtn'}))$(id).hidden=!config.visibility[key];
    $('logoUploadBtn').hidden=config.logo!=='custom';$('takeTitle').textContent=config.title;
    $('charCount').textContent=E.graphemes(config.prompt).length+' chars';
    $('durationLabel').textContent=`${(timeline.duration/1000).toFixed(2)}s · ${config.export.fps} fps${config.steps.length?' · scripted':''}`;
  }
  function updateLogo(model){const logo=config.logo==='auto'?(/^claude\b/i.test(model)?'claude':'openai'):config.logo;const el=$('modelLogo'),key=JSON.stringify([logo,config.customLogo,logo==='monogram'?model:'']);if(el.dataset.key===key)return;el.dataset.key=key;el.replaceChildren();if(logo==='none')return;if(logo==='custom'&&config.customLogo){const im=new Image();im.src=config.customLogo;im.alt='';el.append(im);}else if(logo==='monogram'){const span=document.createElement('span');span.className='model-initial';span.textContent=E.graphemes(model)[0]||'M';el.append(span);}else el.innerHTML=svg(logo==='custom'?'spark':logo);}
  function reserveHeight(){
    const line=$('promptLine').cloneNode(false);line.removeAttribute('id');line.style.cssText=`position:absolute;visibility:hidden;width:${geometry().width-4-config.appearance.padding*2}px;min-height:${config.appearance.fontSize*3.6}px;pointer-events:none`;
    $('composition').append(line);let max=0;
    const candidates=[{text:config.prompt,suggestion:config.suggestion},...timeline.events.filter((s,i,a)=>!a[i+1]||(s.text+s.suggestion).length>=(a[i+1].text+a[i+1].suggestion).length)];
    for(const s of candidates){line.replaceChildren(document.createTextNode(E.join(s.text,s.suggestion)));if(s.suggestion){const hint=$('tabHint').cloneNode(true);hint.hidden=false;hint.removeAttribute('id');hint.style.cssText='font:inherit;font-size:.82em;line-height:1;border:2px solid transparent;padding:1px 8px;margin-left:8px;white-space:nowrap';line.append(hint);}max=Math.max(max,line.offsetHeight);}
    line.remove();const toolbar=$('composer').querySelector('.composer-toolbar').offsetHeight;document.documentElement.style.setProperty('--card-height',Math.max(config.appearance.cardMinHeight,max+config.appearance.padding*2+toolbar+40)+'px');
  }
  function paint(state, live=false){
    $('editablePrompt').hidden=!live;$('playbackText').hidden=live;
    if(live){if(document.activeElement!==$('editablePrompt'))$('editablePrompt').textContent=state.text;}
    else $('playbackText').textContent=state.text;
    const ghost=state.suggestion||'';
    $('ghostText').textContent=ghost?((state.text&&!/\s$/.test(state.text)&&!/^\s/.test(ghost)?' ':'')+ghost):'';
    $('tabHint').hidden=!ghost;$('typingCaret').hidden=live||!state.caret;
    $('placeholder').hidden=Boolean(state.text||ghost);
    $('modelText').textContent=state.model;$('modeText').textContent=state.mode;$('reasoningBtn').title='Reasoning: '+state.reasoning;
    updateLogo(state.model);$('sendBtn').classList.toggle('submitted',state.submitted);$('sendBtn').innerHTML=svg(state.submitted?'check':'send');
    $('composer').dataset.phase=state.phase;
    fit();
  }
  function fit(){
    const a=config.appearance,g=geometry(),composer=$('composer'),baseW=Math.max(g.logicalW,g.x+g.width+30),baseH=Math.max(376,a.cardY+composer.offsetHeight+18);
    const framed=capture||clean||videoFrame;
    const w=framed?config.canvas.width:baseW, h=framed?config.canvas.height:baseH;
    const compScale=(framed?Math.min(w/baseW,h/baseH):1)*config.canvas.scale;
    $('composition').style.transform=`translate(${(w-baseW*compScale)/2}px, ${(h-baseH*compScale)/2}px) scale(${compScale})`;
    $('scene').style.width=w+'px';$('scene').style.height=h+'px';
    const well=$('previewWell'), availW=well.clientWidth-(clean?0:26), availH=clean?well.clientHeight:Math.max(300,Math.min(650,window.innerHeight-330));
    const scale=Math.min(availW/w,availH/h,clean?Infinity:1);
    $('sceneFit').style.width=w*scale+'px';$('sceneFit').style.height=h*scale+'px';$('scene').style.transform=`scale(${scale})`;
  }
  function controls(){ $('scrubber').max=timeline.duration;$('scrubber').value=position;$('timecode').textContent=fmt(position)+' / '+fmt(timeline.duration);$('playBtn').innerHTML=running?'<span>Ⅱ</span> Pause':'<span>▶</span> Play take'; }
  function seek(ms,fromPlayback=false){if(!fromPlayback&&running)pause();position=Math.max(0,Math.min(timeline.duration,Number(ms)||0));playback=true;const state=timeline.at(position);paint(state);$('phaseLabel').textContent=state.phase;controls();return state;}
  function pause(){running=false;playSerial++;soundPlayer.stop();cancelAnimationFrame(raf);controls();}
  function still(){pause();playback=false;closeMenu();paint({text:config.prompt,suggestion:config.suggestion,model:config.model,mode:config.mode,reasoning:config.reasoning,submitted:false,phase:'Editable'},true);$('phaseLabel').textContent='Editable still · click text or controls';}
  async function play(){closeMenu();$('editablePrompt').blur();if(running){pause();return;}if(!playback||position>=timeline.duration)position=0;running=true;const token=++playSerial;controls();let soundClock=null;try{if(!capture)soundClock=await soundPlayer.play(timeline,position);}catch(error){toast(error.message+' The video export will still include sound.');}if(!running||token!==playSerial)return;startTime=performance.now()-position;const tick=now=>{if(!running)return;seek(soundClock?soundClock():now-startTime,true);if(position>=timeline.duration){pause();return;}raf=requestAnimationFrame(tick);};raf=requestAnimationFrame(tick);}
  async function settle(){await document.fonts.ready;await Promise.all([...$('scene').querySelectorAll('img')].map(im=>im.decode().catch(()=>{})));reserveHeight();fit();return true;}
  function configure(input,{save=false,fields=true}={}){const next=E.normalize(input), compiled=E.compile(next);pause();config=next;timeline=compiled;position=0;styles();reserveHeight();if(fields)syncFields();still();controls();settle();if(save)persist();return structuredClone(config);}
  function patch(path,value){const next=structuredClone(config);setPath(next,path,value);if(/^export\.(width|height)$/.test(path)){next.canvas.width=next.export.width;next.canvas.height=next.export.height;}else if(/^canvas\.(width|height)$/.test(path)){next.export.width=next.canvas.width;next.export.height=next.canvas.height;}configure(next,{save:true,fields:false});if(/^(export|canvas)\.(width|height)$/.test(path))fields().forEach(el=>{if(el!==document.activeElement&&/^(export|canvas)\.(width|height)$/.test(el.dataset.field))el.value=getPath(config,el.dataset.field);});}
  fields().forEach(el=>el.addEventListener('input',()=>{const value=el.type==='checkbox'?el.checked:el.hasAttribute('data-list')?el.value.split('\n').map(x=>x.trim()).filter(Boolean):el.type==='number'||el.hasAttribute('data-number')?Number(el.value):el.value;patch(el.dataset.field,value);}));
  $('editablePrompt').addEventListener('input',()=>{config.prompt=$('editablePrompt').innerText.replace(/\r/g,'');timeline=E.compile(config);document.querySelector('[data-field="prompt"]').value=config.prompt;styles();reserveHeight();controls();persist();paint({text:config.prompt,suggestion:config.suggestion,model:config.model,mode:config.mode,reasoning:config.reasoning,submitted:false,phase:'Editable'},true);});
  $('editablePrompt').addEventListener('paste',e=>{e.preventDefault();document.execCommand('insertText',false,e.clipboardData.getData('text/plain'));});
  $('editablePrompt').addEventListener('keydown',e=>{if(e.key==='Tab'&&config.suggestion){e.preventDefault();acceptSuggestion();}else if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();submit();}else if(!e.ctrlKey&&!e.metaKey&&!e.altKey&&!e.isComposing&&(E.graphemes(e.key).length===1||['Backspace','Delete','Enter'].includes(e.key))){soundPlayer.tap(config.audio,['Backspace','Delete'].includes(e.key)?'delete':'key',e.key==='Enter'?'\n':e.key).catch(()=>{});}});
  function acceptSuggestion(){const next=structuredClone(config),accepted=Boolean(next.suggestion);next.prompt=E.join(next.prompt,next.suggestion);next.suggestion='';$('editablePrompt').blur();configure(next,{save:true});if(accepted)soundPlayer.tap(config.audio,'accept').catch(()=>{});$('editablePrompt').focus();const range=document.createRange();range.selectNodeContents($('editablePrompt'));range.collapse(false);const sel=getSelection();sel.removeAllRanges();sel.addRange(range);}
  function submit(){pause();const state=playback?timeline.at(position):{text:config.prompt,model:config.model,mode:config.mode,reasoning:config.reasoning};if(!state.text.trim()){toast('Type a prompt first.');return;}$('submissionTitle').textContent=`${state.model} · ${state.mode} · ${state.reasoning}`;$('submissionText').textContent=state.text;$('submission').hidden=false;$('sendBtn').innerHTML=svg('check');soundPlayer.tap(config.audio,'submit').catch(()=>{});toast('Demo prompt submitted locally.');window.dispatchEvent(new CustomEvent('promptstudio:submit',{detail:structuredClone(state)}));}
  function closeMenu(){ $('composerMenu').hidden=true;if(menuOwner)menuOwner.setAttribute('aria-expanded','false');menuOwner=null; }
  function menu(owner,items,selected,callback,caption){const was=menuOwner===owner&&!$('composerMenu').hidden;closeMenu();if(was)return;const el=$('composerMenu');el.replaceChildren();if(caption){const h=document.createElement('div');h.className='menu-caption';h.textContent=caption;el.append(h);}items.forEach(value=>{const b=document.createElement('button');b.type='button';b.role='menuitem';const txt=document.createElement('span');txt.textContent=value;b.append(txt);if(value===selected){const check=document.createElement('span');check.textContent='✓';b.append(check);}b.onclick=()=>{closeMenu();callback(value);};el.append(b);});el.style.left=Math.max(8,Math.min(owner.offsetLeft,geometry().width-280))+'px';el.hidden=false;menuOwner=owner;owner.setAttribute('aria-expanded','true');el.querySelector('button')?.focus();}
  $('modelBtn').onclick=()=>menu($('modelBtn'),[...new Set([config.model,...config.models])],config.model,v=>{patch('model',v);syncFields();},'Model');
  $('reasoningBtn').onclick=()=>menu($('reasoningBtn'),[...new Set([config.reasoning,...config.reasoningOptions])],config.reasoning,v=>{patch('reasoning',v);syncFields();},'Reasoning effort');
  $('modeBtn').onclick=()=>menu($('modeBtn'),[...new Set([config.mode,...config.modes])],config.mode,v=>{patch('mode',v);syncFields();},'Mode');
  $('moreBtn').onclick=()=>menu($('moreBtn'),['Accept suggestion','Clear prompt','Toggle Base44 logo'],null,v=>{if(v==='Accept suggestion')acceptSuggestion();if(v==='Clear prompt'){patch('prompt','');syncFields();}if(v==='Toggle Base44 logo'){patch('visibility.branding',!config.visibility.branding);syncFields();}});
  document.addEventListener('pointerdown',e=>{if(menuOwner&&!$('composerMenu').contains(e.target)&&!menuOwner.contains(e.target))closeMenu();});
  $('composerMenu').addEventListener('keydown',e=>{const buttons=[...$('composerMenu').querySelectorAll('button')],i=buttons.indexOf(document.activeElement);if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();buttons[(i+(e.key==='ArrowDown'?1:-1)+buttons.length)%buttons.length]?.focus();}});
  $('sendBtn').onclick=submit;$('closeSubmission').onclick=()=>$('submission').hidden=true;
  $('attachBtn').onclick=()=>$('attachmentFile').click();$('attachmentFile').onchange=e=>{attachmentNames.push(...Array.from(e.target.files,f=>f.name));renderAttachments();e.target.value='';};
  function renderAttachments(){const el=$('attachments');el.replaceChildren();el.hidden=!attachmentNames.length;attachmentNames.forEach((name,i)=>{const chip=document.createElement('span');chip.className='attachment-chip';chip.append(document.createTextNode(name));const remove=document.createElement('button');remove.textContent='×';remove.setAttribute('aria-label','Remove '+name);remove.onclick=()=>{attachmentNames.splice(i,1);renderAttachments();};chip.append(remove);el.append(chip);});fit();}
  $('micBtn').onclick=()=>{still();$('micBtn').classList.toggle('mic-active');toast($('micBtn').classList.contains('mic-active')?'Dictation preview on. Type in the composer; no microphone is accessed.':'Dictation preview off.');};
  $('logoUploadBtn').onclick=()=>$('logoFile').click();$('logoFile').onchange=e=>{const file=e.target.files[0];if(!file)return;if(file.size>2000000){toast('Use an image smaller than 2 MB.');return;}const reader=new FileReader();reader.onload=()=>patch('customLogo',reader.result);reader.readAsDataURL(file);};
  $('playBtn').onclick=play;$('restartBtn').onclick=()=>{pause();seek(0);play();};$('stillBtn').onclick=still;$('scrubber').oninput=e=>{pause();closeMenu();seek(e.target.value);};
  document.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>{document.querySelectorAll('[data-tab]').forEach(x=>x.classList.toggle('active',x===b));document.querySelectorAll('[data-panel]').forEach(p=>p.hidden=p.dataset.panel!==b.dataset.tab);});
  $('referenceBtn').onclick=()=>{videoFrame=false;$('referenceBtn').classList.add('selected');$('frameBtn').classList.remove('selected');fit();};$('frameBtn').onclick=()=>{videoFrame=true;$('frameBtn').classList.add('selected');$('referenceBtn').classList.remove('selected');fit();};
  function setClean(value){clean=value;document.body.classList.toggle('clean',value&&!capture);$('exitClean').hidden=!value;fit();}
  $('cleanBtn').onclick=()=>setClean(true);$('exitClean').onclick=()=>setClean(false);
  document.addEventListener('keydown',e=>{if(e.key==='Escape'){closeMenu();if(clean&&!capture)setClean(false);}if((e.ctrlKey||e.metaKey)&&e.key==='Enter'){e.preventDefault();submit();}if(e.code==='Space'&&!['INPUT','TEXTAREA','SELECT'].includes(document.activeElement.tagName)&&!document.activeElement.isContentEditable&&!menuOwner){e.preventDefault();play();}});
  document.querySelectorAll('[data-preset]').forEach(b=>b.onclick=()=>{const sizes={reference:[1088,376],landscape:[1920,1080],portrait:[1080,1920],square:[1080,1080]};const [w,h]=sizes[b.dataset.preset];const next=structuredClone(config);next.canvas.width=w;next.canvas.height=h;next.canvas.scale=1;next.export.width=w;next.export.height=h;configure(next,{save:true});$('frameBtn').click();});
  $('applySteps').onclick=()=>{try{const steps=JSON.parse($('stepsEditor').value||'[]');if(!Array.isArray(steps))throw Error('Use an array of actions.');configure({...config,steps},{save:true});toast('Sequence applied.');}catch(e){$('stepsStatus').textContent=e.message;toast(e.message);}};
  $('applyAgentInput').onclick=()=>{try{configure(window.PromptCaptureInput.prepare($('agentInput').value,config),{save:true});$('agentInputStatus').textContent=`Applied ${config.origin.agent} input · ${(timeline.duration/1000).toFixed(2)}s`;$('frameBtn').click();toast('Agent input applied.');}catch(e){$('agentInputStatus').textContent=e.message;toast(e.message);}};
  $('clearSteps').onclick=()=>configure({...config,steps:[]},{save:true});
  $('previewSound').onclick=async()=>{pause();if(!config.audio.enabled||!config.audio.volume){toast('Enable typing sounds and raise the volume to preview.');return;}try{await soundPlayer.play(E.compile({...config,prompt:'Type',suggestion:'',steps:[],timing:{...config.timing,startDelay:0,endHold:180,cps:7,acceptSuggestion:false,submit:false}}));}catch(e){toast(e.message);}};
  $('resetBtn').onclick=()=>{attachmentNames=[];renderAttachments();$('submission').hidden=true;configure(E.defaults,{save:true});toast('Reference settings restored.');};
  function download(blob,name){const url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),30000);}
  $('saveBtn').onclick=()=>{download(new Blob([JSON.stringify(config,null,2)],{type:'application/json'}),(config.title.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')||'prompt-take')+'.json');toast('Take saved as editable JSON.');};
  $('importBtn').onclick=()=>$('importFile').click();$('importFile').onchange=async e=>{try{const file=e.target.files[0];if(!file)return;configure(JSON.parse(await file.text()),{save:true});toast('Take imported.');}catch(err){toast('Could not import: '+err.message);}e.target.value='';};
  $('exportBtn').onclick=async()=>{
    if(exporting)return;
    if(!apiAvailable){$('offlineHelp').hidden=false;toast('MP4 export uses the included local server.');return;}
    exporting=true;$('exportBtn').disabled=true;$('exportStatus').textContent='Preparing render…';
    try{
      const response=await fetch('/api/render',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(config)});const data=await response.json();if(!response.ok)throw Error(data.error||'Could not start render.');
      while(true){await new Promise(resolve=>setTimeout(resolve,900));const result=await fetch('/api/jobs/'+data.id).then(r=>r.json());if(result.state==='failed')throw Error(result.error);if(result.state==='complete'){const a=document.createElement('a');a.href=result.url;a.download=result.filename;a.click();$('exportStatus').textContent='MP4 ready. Download started.';toast('Your video is ready.');break;}$('exportStatus').textContent=`Rendering ${result.progress||0}% · you can keep editing`;}
    }catch(err){$('exportStatus').textContent=err.message;toast('Export failed: '+err.message);}finally{exporting=false;$('exportBtn').disabled=false;}
  };
  let initial=window.__PROMPT_CONFIG__||E.defaults;
  if(!capture&&!window.__PROMPT_CONFIG__){try{initial=JSON.parse(localStorage.getItem('promptcapture:v1'))||E.defaults;}catch{}}
  // Initialize without calling pause before the first compiled timeline exists.
  timeline=E.compile(E.defaults);config=E.normalize(E.defaults);configure(initial);
  if(!capture&&location.protocol.startsWith('http'))fetch('/api/health').then(r=>r.json()).then(data=>{apiAvailable=data.service==='promptcapture';if(!apiAvailable)throw Error();}).catch(()=>{$('exportStatus').textContent='MP4 export needs the included local server';});
  else if(!capture)$('exportStatus').textContent='Standalone editor · use local server for MP4';
  if(capture){playback=true;seek(0);}else if(params.has('autoplay'))play();
  if(clean&&!capture)$('exitClean').hidden=false;
  window.addEventListener('resize',fit);
  window.PromptCapture=window.PromptStudio={configure:input=>configure(input),fromAgent:input=>configure(window.PromptCaptureInput.prepare(input,config)),seek,pause,play,still,settle,getConfig:()=>structuredClone(config),getDuration:()=>timeline.duration,getTimeline:()=>timeline.events,getSoundEvents:()=>timeline.sounds,inspect:()=>({duration:timeline.duration,position,phase:$('composer').dataset.phase,text:playback?$('playbackText').textContent:$('editablePrompt').textContent,scene:{width:$('scene').offsetWidth,height:$('scene').offsetHeight},composition:{width:$('composer').offsetWidth,height:$('composer').offsetHeight},playing:running,audio:soundPlayer.status()}),ready:settle()};
})();
