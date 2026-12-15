#!/usr/bin/env python3
"""Create an isolated story copy; never mutate an occupied destination."""
from pathlib import Path
import argparse, json, shutil, sys
skill=Path(__file__).resolve().parent.parent
template=skill/'assets/studio'
a=argparse.ArgumentParser()
a.add_argument('--output',required=True)
choice=a.add_mutually_exclusive_group(required=True)
choice.add_argument('--brief')
choice.add_argument('--example',action='store_true')
args=a.parse_args()
dest=Path(args.output).expanduser().resolve()
if dest.exists() and any(dest.iterdir()):a.error('Destination must be new or empty.')
source=Path(args.brief).expanduser().resolve() if args.brief else template/'references/demo-brief.json'
b=json.loads(source.read_text())
sys.path.insert(0,str(template/'scripts'))
import engine
engine.validate(b)
shutil.copytree(template,dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('cache','renders','__pycache__','.DS_Store'))
(dest/'renders').mkdir(exist_ok=True)
(dest/'brief.json').write_text(json.dumps(b,indent=2)+'\n')
print(json.dumps({'project':str(dest),'brief':str(dest/'brief.json'),'start':[sys.executable,str(dest/'scripts/server.py'),'4187'],'url':'http://127.0.0.1:4187'}))
