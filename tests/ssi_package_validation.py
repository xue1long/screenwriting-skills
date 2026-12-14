#!/usr/bin/env python3
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
script=ROOT/'skills/story-structure-design/ssi/tests/ssi_regression.py'
r=subprocess.run([sys.executable,str(script)],capture_output=True,text=True)
print(r.stdout)
if r.returncode: print(r.stderr);sys.exit(r.returncode)
print('{"package_validation":"PASS"}')
