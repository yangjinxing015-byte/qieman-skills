#!/usr/bin/env python3
"""Unified qieman-ui-acceptance-automation runner."""
from __future__ import annotations
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from audit import audit
from reporting import write_acceptance

ROOT=Path(__file__).resolve().parent.parent

def load_env(path):
    if not path.is_file():return
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line or line.lstrip().startswith('#') or '=' not in line:continue
        k,v=line.split('=',1)
        if k.strip() not in os.environ:os.environ[k.strip()]=v.strip().strip('"').strip("'")

def pth(s,base):
    p=Path(s);return p if p.is_absolute() else (base/p).resolve()

def resolve_file(s,base):
    p=pth(s,base)
    return p if p.exists() else pth(s,ROOT)

def main(args=None):
    parser=argparse.ArgumentParser()
    parser.add_argument('--config',default='config.json')
    parser.add_argument('--demo',action='store_true')
    parser.add_argument('--step',choices=['all','figma','frontend','match','audit'],default='all')
    a=parser.parse_args(args)
    cf=Path(a.config).resolve();config=json.loads(cf.read_text(encoding='utf-8'))
    load_env(ROOT/'.env');load_env(cf.parent/'.env')
    out=pth(config.get('output_dir','output/default'),cf.parent);out.mkdir(parents=True,exist_ok=True)
    # Resolve path for reusable original mapper engine without changing its semantics.
    frontend=config.setdefault('frontend',{})
    for key in ('repo_path','storage_state'):
        if frontend.get(key):frontend[key]=str(pth(frontend[key],cf.parent))
    stage_cfg=out/'_runtime-config.json'
    stage_cfg.write_text(json.dumps({**config,'output_dir':str(out)},ensure_ascii=False,indent=2),encoding='utf-8')
    engine=ROOT/'engines'/'mapper'/'scripts'/'run.py'
    if a.step!='audit':
        cmd=[sys.executable,str(engine),'--config',str(stage_cfg)]
        if a.demo:cmd.append('--demo')
        if a.step!='all':cmd.extend(['--step',a.step])
        print('[Step 1] Agent A+B+C: Figma inventory, frontend states, mapping',flush=True)
        result=subprocess.run(cmd,cwd=str(ROOT),env=os.environ.copy())
        if result.returncode:raise RuntimeError('Mapping engine failed; check credentials/network and config')
    required=['figma-frames.json','frontend-inventory.json','figma-url-mapping.json']
    for name in required:
        if not (out/name).is_file():raise FileNotFoundError(f'First run mapping stage: missing {out/name}')
    figma=json.loads((out/required[0]).read_text(encoding='utf-8'))
    frontend_data=json.loads((out/required[1]).read_text(encoding='utf-8'))
    mapping_payload=json.loads((out/required[2]).read_text(encoding='utf-8'))
    mapping=mapping_payload.get('mapping',[]) if isinstance(mapping_payload,dict) else mapping_payload
    # Untrusted mappings are not accepted as design correctness.
    print('[Step 2-3] Automated visual/interaction/dark/responsive audit',flush=True)
    results=audit(mapping,figma,frontend_data,config,out,ROOT,demo=a.demo)
    print('[Step 4] Rendering report from template',flush=True)
    tpl=resolve_file(config.get('acceptance',{}).get('report_template','templates/ui-acceptance-report.html'),cf.parent)
    summary=write_acceptance(out,config,mapping,figma,frontend_data,results,tpl)
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    print('[Done] '+str(out/'ui-acceptance-report.html'))
    return 0

if __name__=='__main__':
    try:sys.exit(main())
    except Exception as e:
        print('[FAIL] '+str(e),file=sys.stderr);sys.exit(1)
