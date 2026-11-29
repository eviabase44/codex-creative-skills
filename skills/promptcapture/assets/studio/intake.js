(function(root,factory){if(typeof module==='object'&&module.exports)module.exports=factory(require('./engine.js'));else root.PromptCaptureInput=factory(root.TypingEngine);})(typeof globalThis!=='undefined'?globalThis:this,function(E){
  function parse(value){
    if(typeof value!=='string')return value;
    const text=value.trim().replace(/^```(?:json)?\s*/i,'').replace(/\s*```$/,'');
    if(text.startsWith('{')){try{return JSON.parse(text);}catch{throw Error('The agent JSON is incomplete or invalid.');}}
    return {prompt:value};
  }
  function prepare(input,base={}){
    let data=parse(input);
    if(!data||typeof data!=='object'||Array.isArray(data))throw Error('Provide prompt text or a JSON object.');
    // Accept text payloads from Claude Messages and Codex/OpenAI Responses exports.
    const responseText=data.output_text || (Array.isArray(data.content)?data.content.filter(x=>x.type==='text').map(x=>x.text).join('\n'):'') || (Array.isArray(data.output)?data.output.flatMap(x=>x.content||[]).filter(x=>x.type==='output_text'||x.type==='text').map(x=>x.text).join('\n'):'');
    if(responseText)data={...data,...parse(responseText)};
    let prompt=typeof data.prompt==='string'?data.prompt:'';
    if(!prompt&&data.app&&typeof data.app==='object'){
      const app=data.app,parts=[];
      if(app.description)parts.push(String(app.description));
      else if(app.name||app.goal)parts.push(`Build ${app.name||'an app'}${app.goal?' that '+String(app.goal).replace(/\.$/,''):''}.`);
      if(app.audience)parts.push(`Design it for ${app.audience}.`);
      if(Array.isArray(app.features)&&app.features.length)parts.push('Include '+app.features.map(String).join(', ').replace(/\.$/,'')+'.');
      if(app.style)parts.push('Visual direction: '+app.style+'.');
      if(Array.isArray(app.constraints))parts.push(...app.constraints.map(String));
      prompt=parts.join(' ');
    }
    if(!prompt&&typeof data.ask==='string')prompt=data.ask;
    if(!prompt&&typeof data.brief==='string')prompt=data.brief;
    if(!prompt.trim())throw Error('The handoff needs prompt text, an ask, or structured app details.');
    const merged={...base,...data,prompt,suggestion:typeof data.suggestion==='string'?data.suggestion:'',steps:Array.isArray(data.steps)?data.steps:[],origin:{agent:['claude','codex','manual'].includes(String(data.source||'').toLowerCase())?String(data.source).toLowerCase():'manual',brief:String(data.brief||data.ask||'')}};
    merged.title=data.title||'New prompt take';
    const c=E.normalize(merged),v=data.video||{};
    const ratios={'9:16':[1080,1920],'16:9':[1920,1080],'1:1':[1080,1080],'4:5':[1080,1350],'4:3':[1440,1080],'reference':[1088,376]};
    const size=ratios[v.aspectRatio||v.format];
    if(size){c.canvas.width=size[0];c.canvas.height=size[1];c.export.width=size[0];c.export.height=size[1];}
    if(v.width!==undefined){c.canvas.width=Number(v.width);c.export.width=Number(v.width);}
    if(v.height!==undefined){c.canvas.height=Number(v.height);c.export.height=Number(v.height);}
    if(v.fps!==undefined)c.export.fps=Number(v.fps);
    c.canvas.layout='responsive';
    if(v.durationSeconds!==undefined){
      if(c.steps.length)throw Error('Use explicit step durations for a scripted sequence; omit video.durationSeconds.');
      const duration=Number(v.durationSeconds)*1000;
      let fixed=c.timing.startDelay+c.timing.endHold;
      const steps=[];
      if(c.suggestion){fixed+=c.timing.suggestionDelay;steps.push({type:'pause',duration:c.timing.suggestionDelay},{type:'suggestion',text:c.suggestion});}
      if(c.timing.acceptSuggestion&&c.suggestion){fixed+=c.timing.acceptDelay;steps.push({type:'pause',duration:c.timing.acceptDelay},{type:'accept'});}
      if(c.timing.submit){fixed+=c.timing.submitDelay;steps.push({type:'pause',duration:c.timing.submitDelay},{type:'submit'});}
      if(!Number.isFinite(duration)||duration<=fixed)throw Error('The video is shorter than its configured holds. Increase duration or reduce the holds.');
      c.steps=[{type:'type',text:prompt,duration:duration-fixed},...steps];
    }
    return E.normalize(c);
  }
  return {parse,prepare};
});
