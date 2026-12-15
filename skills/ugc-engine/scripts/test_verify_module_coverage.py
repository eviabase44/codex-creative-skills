#!/usr/bin/env python3
"""Contract fixtures only: no campaign quality or audiovisual approval."""
import copy,hashlib,importlib.util,json,pathlib,tempfile,unittest
from unittest.mock import patch
HERE=pathlib.Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("coverage",HERE/"verify_module_coverage.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class CoveragePolicyTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=pathlib.Path(self.tmp.name)
  self.media=self.root/"final.fixture";self.media.write_bytes(b"unit fixture final, not a campaign film")
  self.source=self.root/"source.fixture";self.source.write_bytes(b"unit fixture physical source")
  self.image=self.root/"decoded.fixture";self.image.write_bytes(b"unit fixture decoded review binding")
  self.sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
  self.fsha=self.sha(self.media)
  self.lib={"modules":[{"id":k,"start":a,"end":b,"frames":b-a} for k,a,b in [("opening",0,144),("agent-card",494,525),("connections",525,619),("ending",1385,1488)]],"flows":[{"id":"setup","sequence":["opening","agent-card","connections"]}]}
  def evidence(n):return {"path":str(self.image),"sha256":self.sha(self.image),"output_frame":n,"final_media_sha256":self.fsha}
  def review(*ns):return {"status":"pass","reviewer":"fixture-only","decoded_frames":[evidence(n) for n in ns]}
  pr=review(8);pr.update(story_id="story",same_story=True,physical_action="The story's paper plan is unfolded.",source_evidence=[{"source_asset":"physical","source_start_frame":0,"source_end_exclusive":24,"story_id":"story","status":"pass","reviewer":"fixture-only","physical_action":"Unfolding this story plan.","source_media":{"path":str(self.source),"sha256":self.sha(self.source),"frame_count":420}}])
  rows=[{"role":"physical_opening","visible":True,"source_asset":"physical","source_start_frame":0,"source_end_exclusive":24,"output_start_frame":0,"output_end_exclusive":24},{"role":"creator","visible":True,"output_start_frame":24,"output_end_exclusive":48},{"role":"product","visible":True,"module":"opening","timebase":"authored-opening-v1","module_start_frame":0,"module_end_exclusive":144,"output_start_frame":48,"output_end_exclusive":192}]
  for mid,ss,se,a,b in [("agent-card",494,525,192,223),("connections",525,619,223,317),("ending",1385,1488,317,420)]:
   rows.append({"role":"ending" if mid=="ending" else "product","visible":True,"module":mid,"source_start_frame":ss,"source_end_exclusive":se,"output_start_frame":a,"output_end_exclusive":b})
  v={"id":"A","creator_start_frame":24,"product_start_frame":48,"final_media":{"path":str(self.media),"sha256":self.fsha,"frame_count":420},"picture_edl":rows,"voice_edl":[{"speaker_id":"presenter","source_asset":"native","source_start_frame":24,"source_end_exclusive":80,"output_start_frame":24,"output_end_exclusive":80}],"narration_continuity_review":{"status":"pass","reviewer":"fixture-only","final_media_sha256":self.fsha},"readability_review":{"physical_opening":pr,"creator":review(32),"opening":review(48,112,152),"agent-card":review(200),"connections":review(240),"ending":review(350)}}
  vb=copy.deepcopy(v);vb["id"]="B"
  self.record={"deliverable_scope":"complete_ugc","profile":"acquisition-weekly","opening_mode":"visual_hook_first","story_id":"story","requested_flow":"setup","ad_opening_policy":"physical-visual-first-v1","opening_policy_version":1,"expected_variant_ids":["A","B"],"variants":[v,vb]}
  self.source_rate="24/1"
  self.probe=patch.object(m,"media_probe",side_effect=lambda path,*_:{"streams":[{"codec_type":"video","nb_read_frames":"420","r_frame_rate":self.source_rate if path==str(self.source) else "24/1"}]});self.probe.start()
 def tearDown(self):self.probe.stop();self.tmp.cleanup()
 def run_record(self,r=None):return m.verify(self.record if r is None else r,self.lib,self.root)
 def test_new_mode_passes(self):self.assertEqual(self.run_record()["status"],"pass")
 def test_historical_creator_first_still_passes_without_new_fields(self):
  r=copy.deepcopy(self.record);r["ad_opening_policy"]="creator-first-v1"
  for k in ["profile","opening_mode","story_id"]:r.pop(k)
  for v in r["variants"]:
   v.pop("creator_start_frame");v["picture_edl"].pop(0);v["picture_edl"][0]["output_start_frame"]=0;v["readability_review"].pop("physical_opening")
  self.assertEqual(self.run_record(r)["status"],"pass")
 def test_negative_contracts(self):
  cases={
   "explicit_mode_missing":lambda r:r.pop("opening_mode"),
   "wrong_profile":lambda r:r.update(profile="general"),
   "unknown_policy":lambda r:r.update(ad_opening_policy="anything"),
   "one_variant":lambda r:r["variants"].pop(),
   "duplicate_variant_id":lambda r:r["variants"][1].update(id="A"),
   "product_only_opener":lambda r:r["variants"][0]["picture_edl"][0].update(role="product"),
   "missing_creator":lambda r:r["variants"][0]["picture_edl"].pop(1),
   "zero_creator_start":lambda r:r["variants"][0].update(creator_start_frame=0),
   "creator_after_product":lambda r:r["variants"][0].update(creator_start_frame=49),
   "physical_gap":lambda r:r["variants"][0]["picture_edl"][0].update(output_start_frame=1),
   "physical_overlap":lambda r:r["variants"][0]["picture_edl"][0].update(output_end_exclusive=25),
   "physical_retime":lambda r:r["variants"][0]["picture_edl"][0].update(source_end_exclusive=23),
   "unrelated_broll":lambda r:r["variants"][0]["readability_review"]["physical_opening"]["source_evidence"][0].update(story_id="other"),
   "missing_physical_proof":lambda r:r["variants"][0]["readability_review"]["physical_opening"].update(source_evidence=[]),
   "source_hash_wrong":lambda r:r["variants"][0]["readability_review"]["physical_opening"]["source_evidence"][0]["source_media"].update(sha256="wrong"),
   "source_count_wrong":lambda r:r["variants"][0]["readability_review"]["physical_opening"]["source_evidence"][0]["source_media"].update(frame_count=419),
   "unreviewed_source":lambda r:r["variants"][0]["readability_review"]["physical_opening"]["source_evidence"][0].update(status="unverified"),
   "wrong_decoded_frame":lambda r:r["variants"][0]["readability_review"]["physical_opening"]["decoded_frames"][0].update(output_frame=30),
   "wrong_final_binding":lambda r:r["variants"][0]["readability_review"]["physical_opening"]["decoded_frames"][0].update(final_media_sha256="wrong"),
   "missing_native_join":lambda r:r["variants"][0].update(voice_edl=[]),
   "retimed_native_voice":lambda r:r["variants"][0]["voice_edl"][0].update(source_end_exclusive=79),
   "unreviewed_join":lambda r:r["variants"][0]["narration_continuity_review"].update(status="unverified"),
   "short_opening":lambda r:r["variants"][0]["picture_edl"][2].update(module_end_exclusive=143,output_end_exclusive=191),
   "duplicate_opening":lambda r:r["variants"][0]["picture_edl"].append(copy.deepcopy(r["variants"][0]["picture_edl"][2])),
   "missing_ending":lambda r:r["variants"][0]["picture_edl"].pop(),
   "short_ending":lambda r:r["variants"][0]["picture_edl"][-1].update(source_start_frame=1386,output_start_frame=318),
   "duplicate_ending":lambda r:r["variants"][0]["picture_edl"].append(copy.deepcopy(r["variants"][0]["picture_edl"][-1])),
   "ending_not_last":lambda r:r["variants"][0]["picture_edl"].append({"role":"creator","visible":True,"output_start_frame":419,"output_end_exclusive":420}),
   "wrong_actual_count":lambda r:r["variants"][0]["final_media"].update(frame_count=419),
  }
  for name,edit in cases.items():
   with self.subTest(name=name):
    r=copy.deepcopy(self.record);edit(r);self.assertEqual(self.run_record(r)["status"],"fail",name)
 def test_wrong_physical_source_fps_rejected(self):
  self.source_rate="30/1";self.assertEqual(self.run_record()["status"],"fail")

 def selected_fixture(self):
  r=copy.deepcopy(self.record);r['requested_flow']='selected-modules';r['requested_modules']=['opening','script-result']
  self.lib['modules'].append({'id':'script-result','start':1028,'end':1070,'frames':42})
  brief=self.root/'brief.json';brief.write_text(json.dumps({'storyId':'story','sequence':r['requested_modules']}))
  r['selected_flow_brief']={'path':str(brief),'sha256':self.sha(brief),'selection_reason':'Only task-result supports this story; files are unrelated.'}
  for v in r['variants']:
   v['final_media']['frame_count']=337
   result={'role':'product','visible':True,'module':'script-result','source_start_frame':1028,'source_end_exclusive':1070,'output_start_frame':192,'output_end_exclusive':234}
   end=copy.deepcopy(v['picture_edl'][-1]);end.update(output_start_frame=234,output_end_exclusive=337)
   v['picture_edl']=v['picture_edl'][:3]+[result,end]
   rv=copy.deepcopy(v['readability_review']['agent-card']);rv['decoded_frames'][0]['output_frame']=204
   v['readability_review']['script-result']=rv
   v['readability_review']['ending']['decoded_frames'][0]['output_frame']=260
  return r
 def test_selected_actual_opening_result_flow(self):
  r=self.selected_fixture()
  with patch.object(m,'media_probe',side_effect=lambda path,*_:{'streams':[{'codec_type':'video','nb_read_frames':'420' if path==str(self.source) else '337','r_frame_rate':'24/1'}]}):
   result=self.run_record(r);self.assertEqual(result['status'],'pass',result)
   self.assertEqual(result['required_modules'],['opening','script-result','ending'])
 def test_selected_flow_negative_bindings(self):
  base=self.selected_fixture()
  cases={
   'missing_brief':lambda r:r.pop('selected_flow_brief'),
   'wrong_brief_hash':lambda r:r['selected_flow_brief'].update(sha256='wrong'),
   'wrong_story':lambda r:r.update(story_id='other'),
   'missing_reason':lambda r:r['selected_flow_brief'].pop('selection_reason'),
   'omitted_opening':lambda r:r.update(requested_modules=['script-result']),
   'added_unrelated_files':lambda r:r.update(requested_modules=['opening','files','script-result']),
   'duplicate_module':lambda r:r.update(requested_modules=['opening','script-result','script-result']),
   'manual_ending':lambda r:r.update(requested_modules=['opening','script-result','ending']),
   'missing_ending':lambda r:r['variants'][0]['picture_edl'].pop(),
  }
  with patch.object(m,'media_probe',side_effect=lambda path,*_:{'streams':[{'codec_type':'video','nb_read_frames':'420' if path==str(self.source) else '337','r_frame_rate':'24/1'}]}):
   for name,change in cases.items():
    with self.subTest(name=name):
     rec=copy.deepcopy(base);change(rec);self.assertEqual(self.run_record(rec)['status'],'fail',name)

if __name__=="__main__":unittest.main()
