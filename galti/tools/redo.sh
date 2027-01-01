#!/bin/bash
# redo.sh NAME... : render these again (after a change in the engine, the script or the cover)
for n in "$@"; do python3 - $n <<'P'
import json,sys;p=f'/home/user/voxtoon-factory-/galti/jobs/{sys.argv[1]}/{sys.argv[1]}.cover.json';d=json.load(open(p));d['v']=d.get('v',0)+1;json.dump(d,open(p,'w'),ensure_ascii=False)
P
rm -f /tmp/g/sent/$n; done
