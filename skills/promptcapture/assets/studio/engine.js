(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.TypingEngine = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  const defaults = {
    version: 3, title: 'Pantry — first prompt',
    prompt: 'Build a new separate cooking app called PANTRY for a private demonstration.',
    suggestion: 'Keep it as an unpublished draft: do not change sharing or edit any',
    placeholder: 'Describe what you want to build…', tabLabel: 'Tab',
    model: 'Astra 6', models: ['Astra 6', 'Sol 6', 'Luna 6', 'Claude Opus', 'Claude Sonnet', 'Claude Haiku'],
    mode: 'Build', modes: ['Build', 'Plan', 'Ask'],
    reasoning: 'Standard', reasoningOptions: ['Standard', 'High', 'Maximum'],
    logo: 'auto', customLogo: '', font: 'Arial',
    origin: {agent:'manual',brief:''}, branding: {width:164},
    visibility: { branding: true, attachment: true, reasoning: true, mode: true, more: true, microphone: true, send: true },
    appearance: { background: '#f8f7f5', surface: '#fdfdfd', text: '#111111', muted: '#9e9992', border: '#ccc7c0', accent: '#111111', fontSize: 30, radius: 16, cardX: 20, cardY: 102, cardWidth: 1038, cardMinHeight: 256, padding: 24, buttonSize: 30, shadow: true },
    canvas: { width: 1088, height: 376, scale: 1, align: 'center', layout:'responsive' },
    timing: { cps: 18, variation: 0.3, punctuationPause: 180, startDelay: 700, endHold: 1800, suggestionDelay: 350, acceptSuggestion: false, acceptDelay: 1000, submit: false, submitDelay: 700, seed: 44, caret: true },
    audio: { enabled: true, style: 'soft', volume: 0.5, actions: true },
    export: { width: 2176, height: 752, fps: 30 }, steps: []
  };
  const clone = x => JSON.parse(JSON.stringify(x));
  const num = (v, fallback, min, max) => Number.isFinite(Number(v)) ? Math.min(max, Math.max(min, Number(v))) : fallback;
  function normalize(input = {}) {
    if (!input || typeof input !== 'object' || Array.isArray(input)) throw new Error('Configuration must be a JSON object.');
    const c = clone(defaults);
    for (const key of ['title','prompt','suggestion','placeholder','tabLabel','model','mode','reasoning','logo','customLogo','font']) if (typeof input[key] === 'string') c[key] = input[key];
    for (const key of ['models','modes','reasoningOptions']) if (Array.isArray(input[key])) c[key] = input[key].filter(x => typeof x === 'string' && x.trim()).slice(0, 40);
    for (const key of ['visibility','appearance','canvas','timing','export','origin','branding','audio']) if (input[key] && typeof input[key] === 'object') for (const k of Object.keys(c[key])) if (input[key][k] !== undefined) c[key][k] = input[key][k];
    const ranges = {
      appearance: { fontSize:[12,60], radius:[0,60], cardX:[0,1600], cardY:[0,2000], cardWidth:[320,2000], cardMinHeight:[150,1800], padding:[8,90], buttonSize:[16,44] },
      canvas: { width:[240,3840], height:[240,3840], scale:[0.25,2] },
      timing: { cps:[1,120], variation:[0,0.9], punctuationPause:[0,3000], startDelay:[0,10000], endHold:[0,20000], suggestionDelay:[0,5000], acceptDelay:[0,10000], submitDelay:[0,10000], seed:[0,4294967295] },
      export: { width:[240,3840], height:[240,3840], fps:[12,60] }
    };
    for (const [group, entries] of Object.entries(ranges)) for (const [key,[min,max]] of Object.entries(entries)) c[group][key] = num(c[group][key],defaults[group][key],min,max);
    for (const key of ['background','surface','text','muted','border','accent']) if (!/^#[\da-f]{6}$/i.test(c.appearance[key])) c.appearance[key] = defaults.appearance[key];
    for (const key of Object.keys(c.visibility)) c.visibility[key] = Boolean(c.visibility[key]);
    for (const key of ['acceptSuggestion','submit','caret']) c.timing[key] = Boolean(c.timing[key]);
    c.appearance.shadow = Boolean(c.appearance.shadow);
    c.audio.enabled=Boolean(c.audio.enabled);c.audio.actions=Boolean(c.audio.actions);
    c.audio.volume=num(c.audio.volume,0.5,0,1);
    if(!['soft','laptop','mechanical'].includes(c.audio.style))c.audio.style='soft';
    if (!['auto','openai','claude','spark','monogram','none','custom'].includes(c.logo)) c.logo = 'auto';
    c.branding.width=num(c.branding.width,164,60,400);
    if(!['responsive','reference'].includes(c.canvas.layout))c.canvas.layout='responsive';
    c.origin.agent=String(c.origin.agent);c.origin.brief=String(c.origin.brief);
    if (!['Arial','Inter','Studio','Georgia'].includes(c.font)) c.font='Arial';
    if (!/^data:image\/(png|jpeg|webp);base64,/.test(c.customLogo)) c.customLogo = '';
    c.customLogo = c.customLogo.slice(0, 3000000);
    c.steps = Array.isArray(input.steps) ? clone(input.steps).slice(0,200) : [];
    c.export.width = Math.round(c.export.width / 2) * 2;
    c.export.height = Math.round(c.export.height / 2) * 2;
    c.export.fps = Math.round(c.export.fps);
    c.canvas.width = Math.round(c.canvas.width); c.canvas.height = Math.round(c.canvas.height);
    return c;
  }
  const graphemes = text => typeof Intl.Segmenter === 'function' ? Array.from(new Intl.Segmenter(undefined, { granularity:'grapheme' }).segment(text), x=>x.segment) : Array.from(text);
  const join = (a,b) => a + (a && b && !/\s$/.test(a) && !/^\s/.test(b) ? ' ' : '') + b;
  function compile(input) {
    const c = normalize(input);
    let seed = c.timing.seed >>> 0;
    const random = () => { seed = (Math.imul(1664525,seed)+1013904223)>>>0; return seed / 4294967296; };
    let state = { text:'', suggestion:'', model:c.model, mode:c.mode, reasoning:c.reasoning, submitted:false, phase:'Ready' };
    let time = 0;
    const events = [{ at:0, ...state }], sounds=[];
    const sound=(kind,key='')=>sounds.push({at:time,kind,key,index:sounds.length});
    const emit = patch => { state = {...state,...patch}; events.push({at:time,...state}); };
    function type(text, duration) {
      const chars = graphemes(String(text));
      const weights = chars.map(ch => (1000/c.timing.cps)*(1+(random()*2-1)*c.timing.variation) + (/[.,!?;:\n]/.test(ch) ? c.timing.punctuationPause : 0));
      const total = weights.reduce((a,b)=>a+b,0);
      const factor = duration === undefined ? 1 : num(duration, total, 0, 300000) / (total || 1);
      emit({suggestion:'',submitted:false,phase:'Typing'});
      chars.forEach((ch,i)=>{ time += weights[i]*factor; emit({text:state.text+ch});sound('key',ch); });
    }
    time += c.timing.startDelay;
    if (c.steps.length) {
      for (const step of c.steps) {
        if (!step || typeof step !== 'object') throw new Error('Every timeline step must be an object.');
        switch (step.type) {
          case 'type': type(step.text ?? '', step.duration); break;
          case 'pause': emit({phase:'Hold'}); time += num(step.duration,500,0,300000); break;
          case 'model': case 'mode': case 'reasoning': emit({[step.type]:String(step.value ?? ''),phase:'Selection'}); break;
          case 'suggestion': emit({suggestion:String(step.text ?? ''),phase:'Suggestion'}); break;
          case 'accept': if(state.suggestion)sound('accept');emit({text:join(state.text,state.suggestion),suggestion:'',phase:'Accepted'}); break;
          case 'clear': emit({text:'',suggestion:'',submitted:false,phase:'Ready'}); break;
          case 'delete': {
            const chars=graphemes(state.text), n=Math.min(chars.length,Math.round(num(step.count,1,0,10000)));
            const interval=num(step.interval,55,0,2000);
            for(let i=0;i<n;i++){time+=interval;chars.pop();emit({text:chars.join(''),suggestion:'',phase:'Deleting'});sound('delete');} break;
          }
          case 'submit': emit({submitted:true,suggestion:'',phase:'Submitted'});sound('submit'); break;
          default: throw new Error('Unknown timeline action: '+step.type);
        }
      }
    } else {
      type(c.prompt);
      if (c.suggestion) { time+=c.timing.suggestionDelay; emit({suggestion:c.suggestion,phase:'Suggestion'}); }
      if (c.timing.acceptSuggestion && c.suggestion) {time+=c.timing.acceptDelay;emit({text:join(state.text,state.suggestion),suggestion:'',phase:'Accepted'});sound('accept');}
      if (c.timing.submit) {time+=c.timing.submitDelay;emit({submitted:true,suggestion:'',phase:'Submitted'});sound('submit');}
    }
    const actionEnd = time;
    time += c.timing.endHold;
    const duration = Math.max(time,100);
    return {
      config:c, events, sounds, duration, actionEnd,
      at(ms) {
        const t=Math.min(duration,Math.max(0,Number(ms)||0));
        let lo=0,hi=events.length;
        while(lo<hi){const mid=(lo+hi)>>1;if(events[mid].at<=t)lo=mid+1;else hi=mid;}
        const frame=events[Math.max(0,lo-1)];
        return {...frame, time:t, caret:c.timing.caret && !frame.submitted && Math.floor(t/530)%2===0};
      }
    };
  }
  return { defaults, normalize, compile, graphemes, join };
});
