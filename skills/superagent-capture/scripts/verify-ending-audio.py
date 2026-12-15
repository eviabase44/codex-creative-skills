#!/usr/bin/env python3
"""Regression checks for silent SOURCE endings and audible OWN-AD final mixes.

Run in an isolated studio copy. The generated tone is a labeled technical fixture,
never campaign music, a new generation, or evidence of whole-ad creative approval.
"""
from pathlib import Path
import argparse,array,hashlib,importlib.util,json,math,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--project',required=True);p.add_argument('--output',required=True);a=p.parse_args()
project=Path(a.project).resolve();out=Path(a.output).resolve();skill=Path(__file__).resolve().parents[1]
if project==skill/'assets/studio':p.error('Use an isolated project, not the installed template.')
out.mkdir(parents=True,exist_ok=True);sys.path.insert(0,str(project/'scripts'));spec=importlib.util.spec_from_file_location('ending_regression_engine',project/'scripts/engine.py');engine=importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
def probe(f):return json.loads(subprocess.check_output(['ffprobe','-v','quiet','-count_frames','-show_streams','-show_format','-of','json',str(f)]))
def pcm(f):
 data=subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-ac','1','-ar','48000','-f','f32le','-']);samples=array.array('f');samples.frombytes(data);return samples
base=json.loads((project/'brief.json').read_text());cases=[];first=None
for mode in [None,'silent','ending','source']:
 b=dict(base);b.update(kind='ugc',includeOpening=False,openingOwner='parent',includeEnding=True,sequence=['ending','ending'],format='desktop',framing='source')
 if mode is None:b.pop('audio',None)
 else:b['audio']=mode
 f=out/f'ending-{mode or "omitted"}.mp4';r=engine.render(b,f);meta=probe(f);v=next(s for s in meta['streams'] if s['codec_type']=='video');audio=[s for s in meta['streams'] if s['codec_type']=='audio']
 assert not audio and int(v['nb_read_frames'])==103 and v['r_frame_rate']=='24/1'
 assert r['sequence']==['ending'] and r['audioTailSeconds']==0 and r['endingAudio']=='silent'
 assert [x['sourceFrame'] for x in r['frameMap']]==list(range(1385,1488))
 cases.append({'case':'source_asset_'+str(mode or 'omitted'),'status':'pass','audioStreams':0,'frames':103,'sourceFramesInclusive':[1385,1487],'sha256':r['sha256']});first=first or f
# Legacy source mode can retain body audio, but never imports the source ending soundtrack.
b=dict(base);b.update(kind='ugc',includeOpening=False,openingOwner='parent',includeEnding=True,sequence=['activation'],format='desktop',framing='source',audio='source');f=out/'legacy-source-body.mp4';r=engine.render(b,f);samples=pcm(f);boundary=76*2000;tail=samples[boundary+2048:179*2000]
assert tail and max(abs(x) for x in tail)==0 and r['audioTailSeconds']==0
cases.append({'case':'legacy_source_body_then_silent_source_ending','status':'pass','frames':179,'endingPeakAfterAACBoundary':0,'boundaryAllowanceSamples':2048})
# The final editor overlays its own audio. With an audio-free asset, source VO/music cannot enter this graph.
f=out/'OWN_AUDIO_TEST_FIXTURE_NOT_FOR_DELIVERY.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i',str(first),'-f','lavfi','-i','sine=frequency=440:sample_rate=48000:duration=4.291666667','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-t','4.291666667','-movflags','+faststart',str(f)],check=True)
meta=probe(f);assert len([s for s in meta['streams'] if s['codec_type']=='audio'])==1;samples=pcm(f)[:103*2000]
levels=[math.sqrt(sum(x*x for x in samples[i:i+4800])/len(samples[i:i+4800])) for i in range(0,len(samples),4800)]
assert min(levels)>0.01
cases.append({'case':'final_own_audio_continues_over_silent_source','status':'pass','fixtureOnly':True,'audioStreams':1,'minimum100msRms':min(levels),'sourceAudioInputs':0,'frames':103})
result={'status':'pass','engineSha256':hashlib.sha256((project/'scripts/engine.py').read_bytes()).hexdigest(),'cases':cases,'scope':'Source-asset and final-mix layers are tested separately. Synthetic tone is only a technical fixture. No actual ad listening, CTA-caption or publication approval is claimed.'}
(out/'report.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
