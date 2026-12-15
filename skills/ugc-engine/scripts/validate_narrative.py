#!/usr/bin/env python3
"""Fail-closed pre-generation evidence gate. Never judges creative quality or calls a provider."""
from __future__ import annotations
import argparse, datetime as dt, hashlib, json, re
from pathlib import Path

SCHEMA = 'ugc-narrative-gate-v1'
SKILLS = Path(__file__).resolve().parents[2]
CHECKS = ('problem_action_payoff','hook_body_handoff','connected_narration','repetition','awkward_or_sexual_double_meaning','claim_truth_and_demo_scope','shot_line_alignment','hook_research_scope','canonical_ending','current_skills')
FAMILIES = {'promise','everyday_moment','personal_account','product_in_action','bold_claim','pain_callout','new_launch','creator_native','character_comedy','offer_first','visual_spectacle'}
BASE_SKILLS = {'ugc-engine','convo2','captain-hook','camera-language','eye-candy','ai-acting-director','performance-lipsync-director','continuity-supervisor','video-finishing-handoff'}
LIMIT = 'This checks evidence completeness, immutable bindings and a recorded independent editorial decision. It does not prove story quality, product functionality, timing, performance, audible delivery or final-media fidelity. Reviewer identity is a workflow record, not a cryptographic signature. Paid submission still needs the run authorization and current provider preflight.'

def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def norm(s): return re.sub(r'\s+',' ',s).strip()
def parse_date(value):
    try: return dt.datetime.fromisoformat(str(value).replace('Z','+00:00')).replace(tzinfo=dt.timezone.utc) if len(str(value))==10 else dt.datetime.fromisoformat(str(value).replace('Z','+00:00'))
    except (ValueError, TypeError): return None

def text_ok(s): return isinstance(s,str) and len(s.strip())>=8 and s.strip().lower() not in {'pending','unknown','to be added','not applicable'}

def _validate(packet_path, review_path=None, expected_reviewer='/root'):
    errors=[]; editorial_errors=[]; dependencies={}; alerts=[]
    packet_path=Path(packet_path).resolve(); base=packet_path.parent
    def error(code, detail): errors.append({'code':code,'detail':detail})
    def ref(obj, label):
        if not isinstance(obj,dict) or not obj.get('path') or not re.fullmatch('[0-9a-f]{64}',str(obj.get('sha256',''))):
            error('missing_evidence',label+' needs a path and exact SHA256'); return None
        p=Path(obj['path']); p=p if p.is_absolute() else base/p; p=p.resolve()
        if not p.is_file(): error('missing_evidence',label+': '+str(p)); return None
        actual=sha(p); dependencies[str(p)]=actual
        if actual!=obj['sha256']: error('stale_evidence',label+': '+str(p)); return None
        return p
    def ids(values, known, label):
        if not isinstance(values,list) or not values or not all(v in known for v in values): error('unmapped_evidence',label)
    def strings(obj, keys, label):
        for key in keys:
            if not text_ok(obj.get(key)): error('missing_narrative',label+'.'+key)
    try: packet=json.loads(packet_path.read_text())
    except (OSError,ValueError) as e: return {'allow_generation':False,'structural_pass':False,'editorial_pass':False,'errors':[{'code':'invalid_packet','detail':str(e)}],'limits':LIMIT}
    packet_hash=sha(packet_path)
    if packet.get('schema')!=SCHEMA: error('schema','Expected '+SCHEMA)
    for k in ('story_id','variant_id','author_id'):
        if not packet.get(k): error('identity','Missing '+k)
    if packet.get('scope') not in ('new_variant','targeted_revision'): error('scope','Explicit new_variant or targeted_revision required; accepted media is not editable here')
    script_file=ref(packet.get('exact_script'),'exact_script'); script=script_file.read_text() if script_file else ''
    script_hash=sha(script_file) if script_file else None
    lines=packet.get('lines',[]); line_map={}
    if not isinstance(lines,list) or not lines: error('script_lines','Nonempty ordered lines required'); lines=[]
    for row in lines:
        key=row.get('id'); value=row.get('text')
        if not key or key in line_map or not isinstance(value,str) or not value.strip() or row.get('kind') not in ('hook','body','cta'):
            error('script_lines','Unique ID, exact text and hook/body/cta kind required')
        else: line_map[key]=value
    if norm(' '.join(r.get('text','') for r in lines))!=norm(script): error('script_coverage','Ordered line text must cover the complete exact script without omissions or extra words')
    kinds=[r.get('kind') for r in lines]
    if not kinds or kinds[0]!='hook' or kinds[-1]!='cta' or 'body' not in kinds: error('script_structure','Hook, connected body and CTA are required')
    n=packet.get('narrative',{}); strings(n,('concrete_problem','depicted_action','visible_payoff','hook_body_handoff'),'narrative')
    for k in ('problem_line_ids','action_line_ids','payoff_line_ids'): ids(n.get(k),line_map,'narrative.'+k)
    if packet.get('unresolved_findings'): error('unresolved_findings','Packet contains unresolved findings')
    hook=packet.get('hook',{})
    if hook.get('taxonomy') not in FAMILIES: error('hook_taxonomy','Use a documented Captain Hook family')
    ref(hook.get('evidence'),'hook research')
    if not str(hook.get('source_url','')).startswith('https://'): error('hook_evidence','Original user CreativeResearch URL is required')
    if not parse_date(hook.get('observed_at')): error('hook_evidence','ISO observed_at required')
    if not parse_date(hook.get('snapshot_date')):
        partial=hook.get('snapshot_date_precision')=='source_text_year_unprinted' and text_ok(hook.get('snapshot_date')) and text_ok(hook.get('snapshot_date_uncertainty'))
        if not partial: error('hook_evidence','Dated snapshot required; preserve source text and explicit uncertainty when its year is unprinted')
    if hook.get('metric_kind')!='live_ad_share' or hook.get('performance_inference') is not False: error('performance_inference','Live-ad share is not audience performance, spend, CTR or conversion evidence')
    strings(hook,('observation','adaptation','evidence_limits'),'hook')
    research=hook.get('creative_research',{})
    strings(research,('observation',),'CreativeResearch')
    for field in ('style','creative_format'):
        if not isinstance(research.get(field),str) or not research[field].strip(): error('creative_research','Observed '+field+' required')
    ref(research.get('evidence'),'CreativeResearch style/format evidence')
    if not str(research.get('source_url','')).startswith('https://') or not parse_date(research.get('observed_at')): error('creative_research','Original URL and observation date required separately from Captain Hook taxonomy')
    if research.get('metric_kind')!='live_ad_share' or research.get('interpretation')!='prevalence_only' or research.get('performance_inference') is not False: error('performance_inference','CreativeResearch percentages describe live-ad prevalence, never a performance score')
    if packet.get('story_id')=='example-workshop' and re.search(r'\bcome\b',script,re.I): error('workshop_come_ruling','Latest explicit user ruling: no word come in the workshop example copy')
    claims=packet.get('claims',[]); claim_map={}
    if not isinstance(claims,list) or not claims: error('claim_evidence','Nonempty scoped product claim ledger required');claims=[]
    for claim in claims:
        cid=claim.get('id')
        if not cid or cid in claim_map: error('claim_evidence','Unique claim ID required')
        claim_map[cid]=claim
        strings(claim,('claim','scope'),'claim')
        ids(claim.get('line_ids'),line_map,'claim '+str(cid))
        ref(claim.get('evidence'),'claim '+str(cid))
    beats=packet.get('prototype_beats',[])
    if not isinstance(beats,list): error('prototype_beats','List required');beats=[]
    stages=set()
    for beat in beats:
        stages.add(beat.get('stage')); ids(beat.get('line_ids'),line_map,'prototype line map');ids(beat.get('claim_ids'),claim_map,'prototype claim map')
        strings(beat,('observation',),'prototype beat');ref(beat.get('evidence'),'prototype '+str(beat.get('stage')))
        if beat.get('proof_kind') not in ('actual_working_prototype','canonical_illustrative_capture'): error('prototype_scope','Explicit actual prototype or illustrative capture proof required')
    if not {'before','action','result'}<=stages: error('prototype_causality','Before → action → result evidence is required')
    verification=ref(packet.get('prototype_verification'),'actual capture claim verification')
    if verification:
        try:
            pv=json.loads(verification.read_text())
            if pv.get('schema')!='ugc-product-claim-proof-v1' or pv.get('story_id')!=packet.get('story_id'): error('capture_identity','Capture proof must identify the same story')
            if pv.get('proof_kind') not in ('actual_working_prototype','canonical_illustrative_capture'): error('capture_scope','Actual prototype or illustrative capture scope required')
            ref(pv.get('capture'),'reviewed product capture')
            if not set(claim_map)<=set(pv.get('claim_ids',[])): error('capture_claim_map','Every claim must be mapped to the actual reviewed capture')
            pr=pv.get('review',{})
            if pr.get('status')!='pass' or not pr.get('reviewer') or not parse_date(pr.get('reviewed_at')) or pr.get('unresolved_findings')!=[] or not text_ok(pr.get('observations')) or not pr.get('mode'): error('capture_review','Actual capture inspection with explicit scope, observations and no unresolved findings required')
            observed_stages=set()
            for state in pv.get('states',[]):
                observed_stages.add(state.get('stage')); frames=state.get('frames',[])
                if len(frames)!=2 or not all(isinstance(f,int) for f in frames) or frames[0]<0 or frames[1]<=frames[0]: error('capture_frames','Explicit actual capture frame range required')
                ref(state.get('evidence'),'decoded capture state '+str(state.get('stage')))
                if not text_ok(state.get('observation')): error('capture_observation','State needs actual observed facts')
            if not {'before','action','result'}<=observed_stages: error('capture_states','All three actual capture states must have decoded evidence')
            identity=pv.get('identity_checks',[])
            if not isinstance(identity,list): error('capture_identity','Identity check list required');identity=[]
            if not identity and not text_ok(pv.get('identity_not_applicable_reason')): error('capture_identity','Explicit observed identity/state checks or scoped inapplicability required')
            for check in identity:
                if not check.get('field') or 'input_value' not in check or 'result_value' not in check or 'expected_result_value' not in check or check.get('pass') is not True or check.get('result_value')!=check.get('expected_result_value'): error('capture_identity_mismatch','Observed result does not match expected identity/state: '+str(check.get('field')))
        except (ValueError,OSError): error('capture_review','Actual capture verification must be readable JSON')
    generation_direction=ref(packet.get('generation_direction'),'exact provider direction')
    if generation_direction and not text_ok(generation_direction.read_text()): error('generation_direction','Reviewed provider direction cannot be empty')
    direction_path=ref(packet.get('direction'),'direction')
    direction={}
    if direction_path:
        try: direction=json.loads(direction_path.read_text())
        except ValueError: error('direction','Direction is not JSON')
    if direction.get('story_id')!=packet.get('story_id') or direction.get('variant_id')!=packet.get('variant_id'): error('direction_identity','Direction must be for this exact story and variant')
    if direction.get('script_sha256')!=script_hash: error('direction_script','Direction must bind this exact script')
    coverage=set()
    for beat in direction.get('narrative_beats',[]):
        lid=beat.get('script_line_id');coverage.add(lid)
        if lid not in line_map or beat.get('exact_spoken_text')!=line_map.get(lid): error('shot_line_mismatch','Exact line text missing/mismatched: '+str(lid))
        strings(beat,('visual_subject','observable_action','why_this_shot_explains_line'),'shot')
        if beat.get('purpose') not in ('problem','build_action','visible_result','reaction','cta'): error('shot_purpose','Purpose must explain a narrative beat')
        if beat.get('asset_route') not in ('generated_physical','canonical_capture','actual_prototype','canonical_ending'): error('shot_route','Unknown asset route')
        if beat.get('asset_route') in ('actual_prototype','canonical_capture') and not beat.get('reference_evidence_ids'): error('shot_evidence','Product shot needs referenced claim/beat evidence')
        if beat.get('asset_route') in ('actual_prototype','canonical_capture'):
            for cid in beat.get('reference_evidence_ids',[]):
                if cid not in claim_map: error('shot_evidence','Unknown product claim ID '+str(cid))
    if coverage!=set(line_map): error('shot_coverage','Every spoken line needs an aligned purposeful shot plan')
    reads=packet.get('skill_reads',[]);seen=set()
    if not isinstance(reads,list): error('skill_reads','List required');reads=[]
    for read in reads:
        name=read.get('name');seen.add(name);p=ref(read,'skill '+str(name))
        if not parse_date(read.get('read_at')): error('skill_reads','Fresh read_at required for '+str(name))
        if name and (SKILLS/name/'SKILL.md').is_file() and p and p!=(SKILLS/name/'SKILL.md').resolve(): error('skill_snapshot','Use currently installed skill path, not a historical copy: '+name)
        if not text_ok(read.get('application')): error('skill_application','Concrete application required for '+str(name))
        for reference in read.get('references',[]): ref(reference,'skill reference '+str(name))
    ending=packet.get('ending',{});route=ending.get('route')
    required=BASE_SKILLS|({'superagent-capture'} if route=='superagent' else {'promptcapture','app-design-library','story-prototype-library'})
    if not required<=seen: error('current_skills','Missing current skill reads: '+', '.join(sorted(required-seen)))
    ending_asset=ref(ending.get('asset'),'canonical ending');ending_proof=ref(ending.get('composition_evidence'),'ending full-frame composition evidence')
    if route not in ('regular','superagent'): error('ending_route','Regular or superagent required')
    count=103 if route=='superagent' else 48
    for k,v in {'frame_count':count,'fps':24,'full_composition':True,'full_frame_portrait':True,'once':True,'last':True,'source_audio':False,'own_ad_audio':True,'crop_content':False,'stretch':False}.items():
        if ending.get(k)!=v: error('ending_contract','ending.'+k+' must equal '+str(v))
    strings(ending,('composition_method','cta_overlap_plan'),'ending')
    if ending_proof:
        try:
            ep=json.loads(ending_proof.read_text())
            for key,want in {'status':'pass','asset_sha256':sha(ending_asset) if ending_asset else None,'output_width':1080,'output_height':1920,'frame_count':count,'full_frame_portrait':True,'preserves_motion_and_content':True}.items():
                if ep.get(key)!=want: error('ending_evidence','Prepared ending proof '+key+' mismatch')
            if not ep.get('reviewer') or not ep.get('evidence_paths'): error('ending_evidence','Actual prepared-asset review/evidence required')
        except (ValueError,OSError): error('ending_evidence','Ending composition proof must be readable JSON')
    # Narrow attention flags, never an autonomous aesthetic verdict. Reviewer must explicitly address each.
    sentences=[norm(s).lower() for s in re.split(r'(?<=[.!?])\s+',script.strip()) if s.strip()]
    repeated=sorted({s for s in sentences if sentences.count(s)>1})
    if repeated: alerts.append({'id':'duplicate_sentence','detail':repeated})
    for label,pattern in [('possible_double_meaning',r'\b(get it up|put it in|come inside|come together|easy to get into)\b'),('abstract_bridge',r'\b(something concrete|the details go on|reason to come|do the talking)\b')]:
        matches=re.findall(pattern,script,re.I)
        if matches: alerts.append({'id':label,'detail':matches})
    reject_path=Path(__file__).resolve().parents[1]/'references/narrative-rejections.json'
    if reject_path.is_file():
        dependencies[str(reject_path)]=sha(reject_path)
        for rejected in json.loads(reject_path.read_text()).get('rejected_passages',[]):
            if rejected['story_id']==packet.get('story_id') and norm(rejected['text']).lower() in norm(script).lower(): error('known_rejected_passage',rejected['id']+': revise the rejected passage, not its rationale')
    # A positive structural verdict cannot manufacture a separate reviewer decision.
    review={};review_hash=None
    if review_path:
        rp=Path(review_path).resolve()
        try: review=json.loads(rp.read_text());review_hash=sha(rp)
        except (OSError,ValueError): editorial_errors.append({'code':'missing_editorial_review','detail':'Separate readable reviewer record required'})
    else: editorial_errors.append({'code':'missing_editorial_review','detail':'Separate root editorial review is pending'})
    if review:
        if review.get('schema')!='ugc-editorial-review-v1': editorial_errors.append({'code':'editorial_schema','detail':'Expected ugc-editorial-review-v1'})
        if review.get('reviewer_id')!=expected_reviewer or review.get('reviewer_id')==packet.get('author_id'): editorial_errors.append({'code':'independent_reviewer','detail':'Root reviewer must be independent of author'})
        for k,v in [('story_id',packet.get('story_id')),('variant_id',packet.get('variant_id')),('script_sha256',script_hash),('packet_sha256',packet_hash)]:
            if review.get(k)!=v: editorial_errors.append({'code':'stale_editorial_review','detail':'Review '+k+' mismatch'})
        if review.get('decision')!='approved_for_generation' or not parse_date(review.get('reviewed_at')): editorial_errors.append({'code':'editorial_pending','detail':'Explicit dated root approval for generation required'})
        checks=review.get('checks',{})
        for key in CHECKS:
            row=checks.get(key,{})
            if row.get('status')!='pass' or not text_ok(row.get('finding')): editorial_errors.append({'code':'editorial_check','detail':key+' needs a concrete independent finding and pass verdict'})
        if not isinstance(review.get('findings'),list): editorial_errors.append({'code':'editorial_findings','detail':'Explicit findings list required'})
        for f in review.get('findings',[]):
            if f.get('status')!='resolved' or not text_ok(f.get('resolution')): editorial_errors.append({'code':'unresolved_editorial_finding','detail':f.get('id','unnamed')})
        for alert in alerts:
            resolution=review.get('attention_flag_resolutions',{}).get(alert['id'],{})
            if resolution.get('status')!='resolved' or not text_ok(resolution.get('finding')): editorial_errors.append({'code':'unreviewed_attention_flag','detail':alert['id']})
    return {'schema':'ugc-narrative-gate-report-v1','allow_generation':not errors and not editorial_errors,'structural_pass':not errors,'editorial_pass':not editorial_errors,'story_id':packet.get('story_id'),'variant_id':packet.get('variant_id'),'script_sha256':script_hash,'packet_sha256':packet_hash,'review_sha256':review_hash,'dependency_hashes':dependencies,'errors':errors+editorial_errors,'attention_flags':alerts,'limits':LIMIT}

def validate(packet_path, review_path=None, expected_reviewer='/root'):
    try: return _validate(packet_path,review_path,expected_reviewer)
    except (TypeError,KeyError,AttributeError,ValueError,OSError) as exc:
        return {'allow_generation':False,'structural_pass':False,'editorial_pass':False,'errors':[{'code':'malformed_evidence','detail':str(exc)}],'limits':LIMIT}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--packet',required=True);p.add_argument('--review');p.add_argument('--output');args=p.parse_args()
    try: report=validate(args.packet,args.review)
    except (TypeError,KeyError,AttributeError,ValueError,OSError) as exc: report={'allow_generation':False,'structural_pass':False,'editorial_pass':False,'errors':[{'code':'malformed_evidence','detail':str(exc)}],'limits':LIMIT}
    body=json.dumps(report,indent=2)+'\n'
    if args.output: Path(args.output).write_text(body)
    print(body,end='');raise SystemExit(0 if report['allow_generation'] else 1)
if __name__=='__main__':main()
