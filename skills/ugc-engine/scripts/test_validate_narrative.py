"""Synthetic contract regressions only. Passing these does not certify any real creative."""
import copy, importlib.util, json, pathlib, tempfile, unittest
P=pathlib.Path(__file__).with_name('validate_narrative.py'); spec=importlib.util.spec_from_file_location('gate',P);g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)

class NarrativeGate(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.r=pathlib.Path(self.tmp.name)
  self.script='Keep the workshop details together on Base44. People keep asking which date the class is on. Put the print, date and request form on the same page, so they can send a request with their preferred date. Build your workshop website on Base44.'
  self.lines=[{'id':'hook','kind':'hook','text':'Keep the workshop details together on Base44.'},{'id':'problem','kind':'body','text':'People keep asking which date the class is on.'},{'id':'action','kind':'body','text':'Put the print, date and request form on the same page, so they can send a request with their preferred date.'},{'id':'cta','kind':'cta','text':'Build your workshop website on Base44.'}]
  self.put('script.txt',self.script);self.put('evidence.json',{'fixture_only':True});self.put('ending.fixture',b'not a video: validator fixture only')
  self.put('ending-proof.json',{'status':'pass','asset_sha256':g.sha(self.r/'ending.fixture'),'output_width':1080,'output_height':1920,'frame_count':48,'full_frame_portrait':True,'preserves_motion_and_content':True,'reviewer':'synthetic fixture','evidence_paths':['fixture']})
  self.p={'schema':g.SCHEMA,'scope':'targeted_revision','story_id':'fixture_story','variant_id':'fixture_A','author_id':'writer','exact_script':self.ref('script.txt'),'lines':self.lines,'narrative':{'concrete_problem':'A visitor cannot find the date beside the print.','depicted_action':'Open the class and submit a preferred-date request.','visible_payoff':'The local request confirmation preserves the date.','hook_body_handoff':'The shared page answers the date question from the opening.','problem_line_ids':['problem'],'action_line_ids':['action'],'payoff_line_ids':['action']},'hook':{'taxonomy':'everyday_moment','evidence':self.ref('evidence.json'),'source_url':'https://example.com/user-creative-research','observed_at':'2026-12-12T12:00:00+00:00','snapshot_date':'2026-10-22','metric_kind':'live_ad_share','performance_inference':False,'observation':'The source groups everyday task openings.','adaptation':'Show a print and the missing date detail.','evidence_limits':'Ad share only, no audience performance result.'},'claims':[{'id':'request','claim':'A local request can retain the date.','scope':'Fictional local prototype; no seat confirmation.','line_ids':['action'],'evidence':self.ref('evidence.json')}],'prototype_beats':[{'stage':s,'line_ids':['action'],'claim_ids':['request'],'observation':s+' state observed in the local fixture.','proof_kind':'actual_working_prototype','evidence':self.ref('evidence.json')} for s in ('before','action','result')],'skill_reads':[],'ending':{'route':'regular','asset':self.ref('ending.fixture'),'composition_evidence':self.ref('ending-proof.json'),'frame_count':48,'fps':24,'full_composition':True,'full_frame_portrait':True,'once':True,'last':True,'source_audio':False,'own_ad_audio':True,'crop_content':False,'stretch':False,'composition_method':'Canonical portrait composition, no missing content.','cta_overlap_plan':'Native CTA continues across the final logo cut.'},'unresolved_findings':[]}
  for name in sorted(g.BASE_SKILLS|{'promptcapture','app-design-library','story-prototype-library'}):
   path=g.SKILLS/name/'SKILL.md';self.p['skill_reads'].append({'name':name,'path':str(path),'sha256':g.sha(path),'read_at':'2026-12-12T12:00:00+00:00','application':'Synthetic fixture for a concrete stage application.'})
  self.put('generation-direction.txt','Synthetic direction fixture: film the reviewed same-story physical action and presenter.');self.p['generation_direction']=self.ref('generation-direction.txt')
  self.p['hook']['creative_research']={'style':'Problem callout','creative_format':'UGC','evidence':self.ref('evidence.json'),'source_url':'https://example.com/creative-research','observed_at':'2026-12-12T12:00:00+00:00','metric_kind':'live_ad_share','interpretation':'prevalence_only','performance_inference':False,'observation':'Observed format labels describe live-ad share only.'}
  self.put('capture.fixture',b'capture fixture, not actual video')
  self.pv={'schema':'ugc-product-claim-proof-v1','story_id':'fixture_story','proof_kind':'actual_working_prototype','capture':self.ref('capture.fixture'),'claim_ids':['request'],'review':{'status':'pass','reviewer':'synthetic fixture','reviewed_at':'2026-12-12T12:00:00+00:00','mode':'fixture only','observations':'Synthetic decoded-state assertions for contract testing.','unresolved_findings':[]},'states':[{'stage':stage,'frames':[n,n+1],'evidence':self.ref('evidence.json'),'observation':'Synthetic state fixture for '+stage} for n,stage in enumerate(['before','action','result'])],'identity_checks':[{'field':'name','input_value':'Sam Taylor','result_value':'Sam Taylor','expected_result_value':'Sam Taylor','pass':True}]}
  self.put('capture-proof.json',self.pv);self.p['prototype_verification']=self.ref('capture-proof.json')
  self.refresh_direction();self.write();self.review()
 def tearDown(self): self.tmp.cleanup()
 def put(self,name,value):
  p=self.r/name;p.write_bytes(value if isinstance(value,bytes) else (value if isinstance(value,str) else json.dumps(value,indent=2)).encode());return p
 def ref(self,name): return {'path':str(self.r/name),'sha256':g.sha(self.r/name)}
 def refresh_direction(self):
  self.put('direction.json',{'story_id':self.p['story_id'],'variant_id':self.p['variant_id'],'script_sha256':self.p['exact_script']['sha256'],'narrative_beats':[{'script_line_id':x['id'],'exact_spoken_text':x['text'],'purpose':'cta' if x['kind']=='cta' else 'problem','visual_subject':'The same presenter and a real class print.','observable_action':'Hands place the print beside the class details.','why_this_shot_explains_line':'The viewer sees the actual item named by this line.','asset_route':'generated_physical','reference_evidence_ids':[]} for x in self.p['lines']]});self.p['direction']=self.ref('direction.json')
 def write(self): self.put('packet.json',self.p)
 def review(self):
  self.rv={'schema':'ugc-editorial-review-v1','reviewer_id':'/root','reviewed_at':'2026-12-12T12:10:00+00:00','story_id':self.p['story_id'],'variant_id':self.p['variant_id'],'script_sha256':self.p['exact_script']['sha256'],'packet_sha256':g.sha(self.r/'packet.json'),'decision':'approved_for_generation','checks':{k:{'status':'pass','finding':'Synthetic contract fixture only; no creative judgment.'} for k in g.CHECKS},'findings':[],'attention_flag_resolutions':{}};self.put('review.json',self.rv)
 def run_gate(self): return g.validate(self.r/'packet.json',self.r/'review.json')
 def assert_hold(self,code):
  r=self.run_gate();self.assertFalse(r['allow_generation']);self.assertIn(code,[x['code'] for x in r['errors']])
 def test_complete_synthetic_contract(self): self.assertTrue(self.run_gate()['allow_generation'])
 def test_technical_pass_without_editorial_is_not_ready(self):
  r=g.validate(self.r/'packet.json');self.assertTrue(r['structural_pass']);self.assertFalse(r['editorial_pass']);self.assertFalse(r['allow_generation'])
 def test_script_change_invalidates_exact_hash(self): self.put('script.txt',self.script+' Extra claim.');self.assert_hold('stale_evidence')
 def test_packet_change_invalidates_review(self): self.p['narrative']['visible_payoff']='Changed payoff after review.';self.write();self.assert_hold('stale_editorial_review')
 def test_evidence_change_invalidates_bound_record(self): self.put('evidence.json',{'changed':True});self.assert_hold('stale_evidence')
 def test_missing_evidence_and_claim_ids(self):
  for key in ['hook','ending']:
   with self.subTest(key=key):
    p=copy.deepcopy(self.p);self.p[key]['evidence' if key=='hook' else 'composition_evidence']={};self.write();self.review();self.assert_hold('missing_evidence');self.p=p
 def test_live_ad_share_cannot_claim_performance(self): self.p['hook']['performance_inference']=True;self.write();self.review();self.assert_hold('performance_inference')
 def test_missing_prototype_result(self): self.p['prototype_beats'].pop();self.write();self.review();self.assert_hold('prototype_causality')
 def test_shot_text_mismatch(self):
  d=json.loads((self.r/'direction.json').read_text());d['narrative_beats'][1]['exact_spoken_text']='An unrelated claim.';self.put('direction.json',d);self.p['direction']=self.ref('direction.json');self.write();self.review();self.assert_hold('shot_line_mismatch')
 def test_skill_snapshot_hash_is_stale(self): self.p['skill_reads'][0]['sha256']='0'*64;self.write();self.review();self.assert_hold('stale_evidence')
 def test_self_approval_and_unresolved_finding(self):
  self.rv['reviewer_id']='writer';self.rv['findings']=[{'id':'repetition','status':'open'}];self.put('review.json',self.rv);self.assert_hold('independent_reviewer');self.assert_hold('unresolved_editorial_finding')
 def test_missing_editorial_dimensions(self): self.rv['checks'].pop('awkward_or_sexual_double_meaning');self.put('review.json',self.rv);self.assert_hold('editorial_check')
 def test_repeated_sentence_needs_explicit_review(self):
  self.p['lines'].insert(2,{'id':'repeat','kind':'body','text':self.lines[1]['text']});self.put('script.txt',' '.join(x['text'] for x in self.p['lines']));self.p['exact_script']=self.ref('script.txt');self.refresh_direction();self.write();self.review();self.assert_hold('unreviewed_attention_flag')
 def test_double_meaning_requires_contextual_review(self):
  self.p['lines'][1]['text']='Put it in when you are ready.';self.put('script.txt',' '.join(x['text'] for x in self.p['lines']));self.p['exact_script']=self.ref('script.txt');self.refresh_direction();self.write();self.review();self.assert_hold('unreviewed_attention_flag')
 def test_known_rejected_workshop_and_photo_passages(self):
  rejected=json.loads((P.parents[1]/'references/narrative-rejections.json').read_text())['rejected_passages']
  for old in rejected:
   with self.subTest(old=old['id']):
    self.p['story_id']=old['story_id'];self.p['lines'][1]['text']=old['text'];self.put('script.txt',' '.join(x['text'] for x in self.p['lines']));self.p['exact_script']=self.ref('script.txt');self.refresh_direction();self.write();self.review();self.assert_hold('known_rejected_passage')
 def test_letterboxed_or_cropped_ending_cannot_pass_full_frame(self):
  for key in ['full_frame_portrait','full_composition','own_ad_audio']:
   with self.subTest(key=key):
    self.p['ending'][key]=False;self.write();self.review();self.assert_hold('ending_contract');self.p['ending'][key]=True
  self.p['ending']['frame_count']=47;self.write();self.review();self.assert_hold('ending_contract')
 def test_ending_proof_bound_to_actual_asset(self):
  e=json.loads((self.r/'ending-proof.json').read_text());e['asset_sha256']='0'*64;self.put('ending-proof.json',e);self.p['ending']['composition_evidence']=self.ref('ending-proof.json');self.write();self.review();self.assert_hold('ending_evidence')

 def test_creative_research_is_not_captain_hook_taxonomy(self):
  self.p['hook'].pop('creative_research');self.write();self.review();self.assert_hold('creative_research')
 def test_creative_research_95_is_not_performance(self):
  self.p['hook']['creative_research']['interpretation']='95 percent performance';self.write();self.review();self.assert_hold('performance_inference')
 def test_scoped_workshop_come_ruling(self):
  self.p['story_id']='example-workshop';self.p['lines'][1]['text']='See the print before you come to class.';self.put('script.txt',' '.join(x['text'] for x in self.p['lines']));self.p['exact_script']=self.ref('script.txt');self.refresh_direction();self.write();self.review();self.assert_hold('workshop_come_ruling')
 def test_actual_capture_changed(self):
  self.put('capture.fixture',b'replaced capture without new proof');self.assert_hold('stale_evidence')
 def test_photo_sam_to_jamie_mismatch_is_not_bytes_pass(self):
  self.pv['identity_checks'][0]['result_value']='Jamie';self.put('capture-proof.json',self.pv);self.p['prototype_verification']=self.ref('capture-proof.json');self.write();self.review();self.assert_hold('capture_identity_mismatch')
 def test_claim_ledger_without_actual_capture_review_fails(self):
  self.p.pop('prototype_verification');self.write();self.review();self.assert_hold('missing_evidence')
 def test_unprinted_research_year_is_honest_not_fabricated(self):
  self.p['hook']['snapshot_date']='December10 compared with December3';self.p['hook']['snapshot_date_precision']='source_text_year_unprinted';self.p['hook']['snapshot_date_uncertainty']='Year is not visible in the supplied screenshot.';self.write();self.review();self.assertTrue(self.run_gate()['allow_generation'])
 def test_undated_research_without_uncertainty_fails(self):
  self.p['hook']['snapshot_date']='Unknown date';self.write();self.review();self.assert_hold('hook_evidence')
 def test_unreviewed_provider_direction_change_fails(self):
  self.put('generation-direction.txt','Unrelated provider shot direction substituted later.');self.assert_hold('stale_evidence')
 def test_missing_provider_direction_fails(self):
  self.p.pop('generation_direction');self.write();self.review();self.assert_hold('missing_evidence')
 def test_malformed_record_fails_closed(self):
  self.p['prototype_beats']=[None];self.write();self.review();self.assert_hold('malformed_evidence')

if __name__=='__main__':unittest.main(verbosity=2)
