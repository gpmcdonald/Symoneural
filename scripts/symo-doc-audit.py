#!/usr/bin/env python3
from pathlib import Path
import sys,re
root=Path(__file__).resolve().parents[1]
errors=[]
sections=['## Purpose','## Prerequisites','## Hold Point','## Long-Hand Method','## Script Method','## Evidence To Preserve','## Common Failures And Workarounds','## Coder Fallback Method','## Deviation Rule']
wfs=sorted((root/'workflows').glob('*/README.md'))
for rd in wfs:
    t=rd.read_text(encoding='utf-8')
    for s in sections:
        if s not in t: errors.append(f'{rd.relative_to(root)} missing {s}')
    slug=rd.parent.name
    if not (rd.parent/'run.sh').exists(): errors.append(f'{rd.relative_to(root)} missing run.sh')
    cp=root/'prompts'/'coder'/f'{slug}-fallback.md'
    if not cp.exists(): errors.append(f'{rd.relative_to(root)} missing {cp.relative_to(root)}')
    else:
        c=cp.read_text(encoding='utf-8').lower()
        for q in ['## prerequisites','evidence that must be preserved','known failure classes already considered','failure classification','re-verification procedure','human authorization']:
            if q not in c: errors.append(f'{cp.relative_to(root)} missing {q}')
for f in ['README.md','EXECUTE-FIRST.md','IMMEDIATE-ACTIONS.md','Build-Stages.md','Runtime-Registry.md','Source-Dependencies.md','Security-Threat-Model.md','Operations.md','Data-State-Model.md','Testing-Strategy.md','System-Definition-of-Done.md','Commissioning.md','Architecture-Decisions.md','Governance.md']:
    if not (root/f).exists(): errors.append('missing core file: '+f)
# source locks need required headers
sl=root/'config/source-locks.tsv'
if not sl.exists(): errors.append('missing config/source-locks.tsv')
else:
    h=sl.read_text(encoding='utf-8').splitlines()[0].split('\t')
    for col in ['VerifiedByMethod','VerifiedOn','SHA256','LicenseChecksum']:
        if col not in h: errors.append('source-locks missing column '+col)
# ordered workflow index should list every workflow exactly once before coder section
idx=(root/'workflows/README.md').read_text(encoding='utf-8') if (root/'workflows/README.md').exists() else ''
for rd in wfs:
    slug=rd.parent.name
    if idx.count(f'`{slug}`') != 1: errors.append(f'workflow index count for {slug} != 1')
if errors:
    print('DOC AUDIT: FAIL')
    for e in errors: print(' -',e)
    sys.exit(1)
print(f'DOC AUDIT: PASS ({len(wfs)} workflows)')
