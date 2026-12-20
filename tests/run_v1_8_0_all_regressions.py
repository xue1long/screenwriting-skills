#!/usr/bin/env python3
from pathlib import Path
import subprocess,sys,json
ROOT=Path(__file__).resolve().parents[1]
commands=[[sys.executable,str(ROOT/'tests/run_v1_8_0_regression.py')],[sys.executable,str(ROOT/'skills/story-structure-design/ssi/tests/ssi_regression.py')],[sys.executable,str(ROOT/'tests/repo_consistency.py')]]
results=[]
for cmd in commands:
 r=subprocess.run(cmd,capture_output=True,text=True)
 print(r.stdout)
 if r.stderr: print(r.stderr,file=sys.stderr)
 results.append({'command':Path(cmd[-1]).name,'returncode':r.returncode})
summary={'status':'PASS' if all(x['returncode']==0 for x in results) else 'FAIL','suites':results}
out=ROOT/'audits/V1.8.0_ALL_REGRESSION_RESULTS.json'
out.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
sys.exit(0 if summary['status']=='PASS' else 1)
