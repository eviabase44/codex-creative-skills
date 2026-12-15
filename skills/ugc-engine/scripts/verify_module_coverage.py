#!/usr/bin/env python3
"""Check scoped ad openings and canonical product coverage in final EDLs.

Checks media/evidence bindings and recorded reviews, not visual/audio perception.
"""
from pathlib import Path
import argparse,json,hashlib,subprocess
from functools import lru_cache

@lru_cache(maxsize=16)
def media_probe(path,size,mtime):
 return json.loads(subprocess.check_output(["ffprobe","-v","quiet","-count_frames","-show_streams","-of","json",path]))

def integer(value):
 return isinstance(value,int) and not isinstance(value,bool)

def verify(record,library,evidence_root=None):
 root=Path(evidence_root or ".").resolve()
 def path_for(value):
  p=Path(value);return p if p.is_absolute() else root/p
 modules={m['id']:m for m in library['modules']};flows={f['id']:f['sequence'] for f in library.get('flows',[])}
 scope=record.get('deliverable_scope');flow=record.get('requested_flow');errors=[]
 policy=record.get('ad_opening_policy');physical_first=policy=='physical-visual-first-v1'
 if scope not in ['complete_ugc','standalone_insert']:return {'status':'fail','errors':['Set explicit deliverable_scope.']}
 if scope=='complete_ugc':
  if flow=='selected-modules':
   required=record.get('requested_modules',[])
   if record.get('profile')!='acquisition-weekly' or not isinstance(required,list) or not required or required[0]!='opening' or len(required)!=len(set(required)) or any(mid not in modules or mid=='ending' for mid in required):
    return {'status':'fail','errors':['Selected complete flow requires acquisition-weekly and explicit distinct canonical requested_modules starting with opening; ending is owned separately.']}
   binding=record.get('selected_flow_brief',{})
   try:
    file=path_for(binding['path']);brief=json.loads(file.read_text())
    if hashlib.sha256(file.read_bytes()).hexdigest()!=binding.get('sha256') or brief.get('storyId',brief.get('story_id'))!=record.get('story_id') or brief.get('sequence')!=required or not binding.get('selection_reason'):
     errors.append('Selected module flow must match the exact hashed same-story brief sequence and stated selection reason.')
   except (KeyError,TypeError,ValueError,OSError):errors.append('Selected module flow needs a readable same-story brief and hash binding.')
   required=list(required)+['ending']
  else:
   if flow not in flows:return {'status':'fail','errors':['Record a current canonical named flow or an explicit brief-bound selected-modules flow.']}
   required=list(flows[flow])
  if policy not in ['creator-first-v1','physical-visual-first-v1']:errors.append('Complete UGC requires a supported explicit ad_opening_policy.')
  if physical_first:
   if record.get('profile')!='acquisition-weekly' or record.get('opening_mode')!='visual_hook_first':errors.append('physical-visual-first-v1 requires acquisition-weekly plus explicit opening_mode=visual_hook_first.')
   if not isinstance(record.get('story_id'),str) or not record['story_id'].strip():errors.append('Physical-first coverage requires the exact story_id.')
   if 'ending' not in modules:return {'status':'fail','errors':['Canonical ending module is missing from the supplied library.']}
   if 'ending' not in required:required.append('ending')
  if flow=='legacy-setup':
   legacy=record.get('legacy_setup_request',{})
   if legacy.get('explicit') is not True or not legacy.get('reference'):errors.append('legacy-setup requires an explicit legacy request reference; it is not a current default.')
 else:
  required=record.get('requested_modules',[])
  if not required or any(m not in modules for m in required):return {'status':'fail','errors':['An insert needs explicit valid requested_modules.']}
 variants=record.get('variants',[])
 if not variants:errors.append('No final variants/EDLs supplied.')
 expected=record.get('expected_variant_ids',[])
 if scope=='complete_ugc' and physical_first and (len(expected)!=2 or len(variants)!=2):errors.append('Acquisition physical-first coverage requires exactly two final variants for this story.')
 if scope=='complete_ugc' and (not expected or len(expected)!=len(set(expected))):errors.append('Complete UGC needs explicit distinct expected_variant_ids.')
 if expected and (sorted(v.get('id','') for v in variants)!=sorted(expected)):errors.append('Final variants do not match the requested variant manifest.')
 opening=record.get('required_opening')
 if opening and opening.get('module') not in required:errors.append('Required opening must belong to the requested flow.')
 coverage=[]
 for variant in variants:
  label=variant.get('id','unnamed');edl=[dict(x) for x in variant.get('picture_edl',[])];review=variant.get('readability_review',{});rows=[];previous_end=-1
  asset=variant.get('final_media',{});actual_hash=None;total_frames=0
  try:
   file=path_for(asset['path']);actual_hash=hashlib.sha256(file.read_bytes()).hexdigest()
   if actual_hash!=asset.get('sha256'):errors.append(f'{label}: final media hash mismatch.')
   st=file.stat();meta=media_probe(str(file),st.st_size,st.st_mtime_ns);video=next(x for x in meta['streams'] if x['codec_type']=='video');total_frames=int(video['nb_read_frames'])
   if asset.get('frame_count')!=total_frames or video['r_frame_rate']!='24/1':errors.append(f'{label}: final frame count/fps mismatch.')
  except (KeyError,TypeError,ValueError,OSError,StopIteration,subprocess.CalledProcessError):errors.append(f'{label}: actual final media identity/probe is missing or invalid.')
  def check_review(mid,windows):
   seen=review.get(mid,{})
   if seen.get('status')!='pass' or not seen.get('reviewer') or not seen.get('decoded_frames'):errors.append(f'{label}/{mid}: readable actual encoded picture needs reviewer and decoded-frame evidence.')
   evidence=seen.get('decoded_frames',[])
   if not isinstance(evidence,list):errors.append(f'{label}/{mid}: decoded-frame evidence must be structured.');evidence=[]
   for item in evidence:
    try:
     f=path_for(item['path']);n=item['output_frame']
     if not integer(n) or not any(a<=n<b for a,b in windows):errors.append(f'{label}/{mid}: evidence frame lies outside visible module windows.')
     if item['final_media_sha256']!=actual_hash:errors.append(f'{label}/{mid}: evidence is bound to a different final media hash.')
     if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=item['sha256']:errors.append(f'{label}/{mid}: decoded-frame evidence file/hash is missing or invalid.')
    except (KeyError,TypeError,ValueError,OSError):errors.append(f'{label}/{mid}: invalid decoded-frame evidence.')
   return evidence
  product_start=variant.get('product_start_frame',record.get('product_start_frame'))
  if scope=='complete_ugc':
   start_ok=integer(product_start) and 0<product_start<total_frames
   if not start_ok:errors.append(f'{label}: first product frame must be a positive per-variant integer after the presenter.')
   visible=[x for x in edl if x.get('visible') is True]
   products=[x for x in visible if x.get('role') in ['product','prompt'] or x.get('module') in modules and x.get('module')!='ending']
   if not products or any(not integer(x.get('output_start_frame')) for x in products) or min(x.get('output_start_frame',-1) for x in products)!=product_start:errors.append(f'{label}: declared product start must be the actual first visible product shot.')
   creator_start=variant.get('creator_start_frame',record.get('creator_start_frame')) if physical_first else 0
   creator_start_ok=integer(creator_start) and start_ok and (0<creator_start<product_start if physical_first else creator_start==0)
   if not creator_start_ok:errors.append(f'{label}: physical-first requires 0 < creator_start_frame < product_start_frame.')
   if physical_first:
    prefix=[x for x in visible if integer(x.get('output_start_frame')) and start_ok and x['output_start_frame']<product_start]
    if any(x.get('module') in modules or x.get('role') not in ['physical_opening','creator'] for x in prefix):errors.append(f'{label}: the prefix must be physical opening, then creator, with no product or unrelated role.')
    physical=[x for x in prefix if x.get('role')=='physical_opening']
    physical.sort(key=lambda x:x['output_start_frame']);cursor=0;valid_physical=[]
    pr=review.get('physical_opening',{})
    source_evidence=pr.get('source_evidence',[])
    if not isinstance(source_evidence,list):source_evidence=[];errors.append(f'{label}: physical source evidence must be a list.')
    if pr.get('story_id')!=record.get('story_id') or pr.get('same_story') is not True or not isinstance(pr.get('physical_action'),str) or not pr['physical_action'].strip():errors.append(f'{label}: physical opening needs a concrete motivated action and same-story review.')
    for x in physical:
     a,b=x.get('output_start_frame'),x.get('output_end_exclusive')
     if not creator_start_ok or not all(integer(n) for n in [a,b]) or a!=cursor or not a<b<=creator_start:
      errors.append(f'{label}: physical opening must cover frame zero through creator_start_frame without gaps/overlap.');continue
     valid_physical.append((a,b));cursor=b
     ss,se=x.get('source_start_frame'),x.get('source_end_exclusive');sid=x.get('source_asset')
     if not all(integer(n) for n in [ss,se]) or not 0<=ss<se or se-ss!=b-a or not sid:
      errors.append(f'{label}: physical opening needs exact unretimed source/output ranges and a source_asset.');continue
     matches=[e for e in source_evidence if isinstance(e,dict) and e.get('source_asset')==sid and e.get('source_start_frame')==ss and e.get('source_end_exclusive')==se]
     if len(matches)!=1:errors.append(f'{label}: each physical source interval needs one exact reviewed evidence binding.');continue
     e=matches[0]
     if e.get('story_id')!=record.get('story_id') or e.get('status')!='pass' or not e.get('reviewer') or not isinstance(e.get('physical_action'),str) or not e['physical_action'].strip():errors.append(f'{label}: physical source review is missing, unrelated, or not passed.')
     try:
      source=e['source_media'];f=path_for(source['path'])
      if hashlib.sha256(f.read_bytes()).hexdigest()!=source.get('sha256'):errors.append(f'{label}: physical source hash mismatch.')
      st=f.stat();meta=media_probe(str(f),st.st_size,st.st_mtime_ns);video=next(v for v in meta['streams'] if v['codec_type']=='video');n=int(video['nb_read_frames'])
      if video['r_frame_rate']!='24/1' or source.get('frame_count')!=n or se>n:errors.append(f'{label}: physical source requires verified 24fps frame count/ranges; conform and bind a derivative explicitly.')
     except (KeyError,TypeError,ValueError,OSError,StopIteration,subprocess.CalledProcessError):errors.append(f'{label}: physical source media identity/probe is missing or invalid.')
    if not physical or not creator_start_ok or cursor!=creator_start:errors.append(f'{label}: no complete physical opening before the presenter.')
    check_review('physical_opening',valid_physical)
   elif start_ok and any(integer(x.get('output_start_frame')) and x['output_start_frame']<product_start and (x.get('role')!='creator' or x.get('module') in modules) for x in visible):errors.append(f'{label}: the initial picture interval belongs to the UGC presenter before any product cut.')
   creators=[x for x in visible if x.get('role')=='creator' and x.get('module') not in modules and integer(x.get('output_start_frame')) and integer(x.get('output_end_exclusive')) and start_ok and x['output_start_frame']<product_start]
   creators.sort(key=lambda x:x['output_start_frame']);cursor=creator_start;valid_creator=[]
   for x in creators:
    a,b=x['output_start_frame'],x['output_end_exclusive']
    if not creator_start_ok or a!=cursor or not a<b<=product_start:errors.append(f'{label}: creator picture must cover its declared start through the first-product cut without gaps or overlap.')
    else:valid_creator.append((a,b))
    cursor=b
   if not creators or cursor!=product_start:errors.append(f'{label}: complete ad needs visible creator coverage before product.')
   check_review('creator',valid_creator)
   voice=[]
   for x in variant.get('voice_edl',[]):
    vals=[x.get(k) for k in ['source_start_frame','source_end_exclusive','output_start_frame','output_end_exclusive']]
    if not all(integer(n) for n in vals) or not x.get('speaker_id') or not x.get('source_asset'):continue
    ss,se,a,b=vals
    if 0<=ss<se and 0<=a<b<=total_frames and se-ss==b-a:voice.append(x)
   crossing=start_ok and any(x['output_start_frame']<product_start<x['output_end_exclusive'] for x in voice)
   adjoining=start_ok and any(a['output_end_exclusive']==product_start==b['output_start_frame'] and a['speaker_id']==b['speaker_id'] and a['source_asset']==b['source_asset'] for a in voice for b in voice)
   if not crossing and not adjoining:errors.append(f'{label}: native same-speaker narration must continue without an output gap across the first-product cut.')
   nr=variant.get('narration_continuity_review',{})
   if nr.get('status')!='pass' or not nr.get('reviewer') or nr.get('final_media_sha256')!=actual_hash:errors.append(f'{label}: continuing narration needs an actual-final-bound join review.')
  if 'opening' in required:
   if scope=='complete_ugc' and record.get('opening_policy_version')!=1:errors.append(f'{label}: declare current opening_policy_version=1.')
   clips=[x for x in edl if x.get('module')=='opening' and x.get('visible') is True]
   if scope=='complete_ugc' and (len(clips)!=1 or clips[0].get('module_start_frame')!=0 or clips[0].get('module_end_exclusive')!=144 or clips[0].get('output_start_frame')!=product_start or clips[0].get('output_end_exclusive')!=(product_start+144 if integer(product_start) else None)):errors.append(f'{label}: approved opening must be visible once in full at the declared first-product frame.')
   for x in clips:
    if x.get('timebase')!='authored-opening-v1' or 'source_start_frame' in x or 'source_end_exclusive' in x:errors.append(f'{label}: opening requires its authored clock, never fake video-source ranges.')
    x['source_start_frame']=x.get('module_start_frame');x['source_end_exclusive']=x.get('module_end_exclusive')
  for mid in required:
   clips=[x for x in edl if x.get('module')==mid and x.get('visible') is True]
   if not clips:errors.append(f'{label}: requested {mid} is absent from visible final picture.');continue
   clips.sort(key=lambda x:x.get('output_start_frame',-1));valid=[]
   for x in clips:
    values=[x.get(k) for k in ['source_start_frame','source_end_exclusive','output_start_frame','output_end_exclusive']]
    if not all(integer(v) for v in values):errors.append(f'{label}/{mid}: use integer source/output frame ranges.');continue
    ss,se,a,b=values;m=modules[mid]
    if not (m['start']<=ss<se<=m['end'] and 0<=a<b<=total_frames):errors.append(f'{label}/{mid}: invalid source/output range.');continue
    if b-a!=se-ss:errors.append(f'{label}/{mid}: source cadence changed; supply a separately verified explicit adaptation.');continue
    valid.append(x)
   if not valid:continue
   if opening and opening.get('module')==mid:
    ss=opening.get('source_start_frame');se=opening.get('source_end_exclusive');a=opening.get('output_start_frame')
    if not all(integer(v) for v in [ss,se,a]) or not (modules[mid]['start']<=ss<se<=modules[mid]['end'] and a>=0):errors.append(f'{label}/{mid}: invalid requested opening range.')
    else:
     pairs=[(src,x['output_start_frame']+src-x['source_start_frame']) for x in valid for src in range(x['source_start_frame'],x['source_end_exclusive'])]
     want=[(src,a+src-ss) for src in range(ss,se)]
     if pairs!=want:errors.append(f'{label}/{mid}: final picture does not cover the exact requested opening range/placement.')
   if mid=='ending' and scope=='complete_ugc' and (physical_first or flow=='selected-modules'):
    canonical=modules[mid]
    if canonical.get('start')!=1385 or canonical.get('end')!=1488 or canonical.get('frames')!=103:errors.append(f'{label}: canonical Superagent ending must retain source[1385,1488), 103 frames.')
    if len(clips)!=1 or len(valid)!=1 or valid[0]['source_start_frame']!=1385 or valid[0]['source_end_exclusive']!=1488 or valid[0]['output_end_exclusive']!=total_frames:errors.append(f'{label}: complete Superagent ending must appear once, intact, and last for 103 frames.')
    if any(x.get('visible') is True and x.get('module')!='ending' and integer(x.get('output_end_exclusive')) and valid and x['output_end_exclusive']>valid[0]['output_start_frame'] for x in edl):errors.append(f'{label}: another visible row overlaps or follows the canonical ending.')
   start=min(x['output_start_frame'] for x in valid);end=max(x['output_end_exclusive'] for x in valid)
   if start<previous_end:errors.append(f'{label}: requested flow order is broken before {mid}.')
   previous_end=end
   evidence=check_review(mid,[(x['output_start_frame'],x['output_end_exclusive']) for x in valid])
   if mid=='opening' and scope=='complete_ugc' and integer(product_start):
    evidence_frames=[x.get('output_frame') for x in evidence if isinstance(x,dict) and integer(x.get('output_frame'))]
    for phase,a,b in [('greeting',0,16),('completed prompt',64,88),('preparation',104,144)]:
     if not any(product_start+a<=n<product_start+b for n in evidence_frames):errors.append(f'{label}/opening: actual decoded {phase} evidence is missing.')
   rows.append({'module':mid,'source_module_frames':modules[mid]['frames'],'visible_output_frames':sum(x['output_end_exclusive']-x['output_start_frame'] for x in valid),'first_output_frame':start,'last_output_exclusive':end})
  coverage.append({'variant':label,'creator_start_frame':variant.get('creator_start_frame',record.get('creator_start_frame')) if physical_first else 0,'product_start_frame':product_start,'modules':rows})
 return {'status':'fail' if errors else 'pass','ad_opening_policy':policy,'requested_flow':flow,'required_modules':required,'coverage':coverage,'errors':errors,'scope':'Final-media and physical-source hash/probe, scoped physical/creator/product and native-voice EDL ranges/order, evidence-file hashes/binding and recorded reviews only. Does not watch/listen to the film, prove speaker identity or source-image fidelity; actual encoded visual/audio quality requires the cited review.'}

if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--record',required=True);a.add_argument('--library',default='~/.codex/skills/superagent-capture/references/library.json');a.add_argument('--out');args=a.parse_args();result=verify(json.loads(Path(args.record).read_text()),json.loads(Path(args.library).read_text()),Path(args.record).resolve().parent);text=json.dumps(result,indent=2)+'\n'
 if args.out:Path(args.out).write_text(text)
 print(text,end='');raise SystemExit(0 if result['status']=='pass' else 1)
