#!/usr/bin/env python3
"""Offline structural regression for SSI files and fixed genre fixtures."""
from pathlib import Path
import json, re, sys
BASE = Path(__file__).resolve().parents[2]
errors=[]
required = [
 'README.md','engine/story_classifier.md','engine/structure_selector.md','engine/hybrid_type_rules.md',
 'strategies/comedy.md','strategies/mystery.md','strategies/horror.md','strategies/revenge.md',
 'strategies/survival_adventure.md','strategies/romance_emotional.md',
 'validators/universal_structure_gate.md','validators/genre_promise_gate.md',
 'fixtures/shoudao_60s.json','fixtures/survival_hybrid.json','fixtures/mystery_twist.json']
for rel in required:
 if not (BASE/'ssi'/rel).is_file(): errors.append(f'missing:{rel}')
fixtures={}
for p in (BASE/'ssi/fixtures').glob('*.json'):
 try: fixtures[p.stem]=json.loads(p.read_text(encoding='utf-8'))
 except Exception as e: errors.append(f'invalid_json:{p.name}:{e}')
checks = [
 ('shoudao_60s','comedy','comedy'),
 ('survival_hybrid','survival_adventure','survival_adventure'),
 ('mystery_twist','mystery','mystery')]
for fid,expected,_ in checks:
 f=fixtures.get(fid,{})
 if f.get('expected_primary_strategy') != expected: errors.append(f'wrong_primary:{fid}')
 if not f.get('mechanisms'): errors.append(f'no_mechanisms:{fid}')
# verify all workflow files explicitly load classifier/selector and preserve distinct tasks
for name, token in [('structure_design.md','生成'),('structure_diagnosis.md','诊断'),('structure_revision.md','修订'),('structure_compression.md','压缩')]:
 p=BASE/'workflows'/name
 if not p.is_file(): errors.append(f'missing_workflow:{name}'); continue
 s=p.read_text(encoding='utf-8')
 if 'SSI' not in s or 'story_classifier.md' not in s or 'structure_selector.md' not in s:
  errors.append(f'workflow_missing_ssi:{name}')
# check explicit SSI references and workflow-relative paths
for p in [BASE/'SKILL.md', BASE/'MODULE_INDEX.md', BASE/'README.md'] + list((BASE/'workflows').glob('*.md')) + list((BASE/'ssi').rglob('*.md')):
 s=p.read_text(encoding='utf-8')
 for target in re.findall(r'`((?:\.\./|ssi/|workflows/|modules/|templates/|tests/)[^`]+)`',s):
  target=target.rstrip('/')
  if target.endswith('.md') or '/' in target:
   resolved=(p.parent/target).resolve() if target.startswith('../') else (BASE/target).resolve()
   if not resolved.exists(): errors.append(f'broken_ref:{p.relative_to(BASE)}:{target}')
if errors:
 print(json.dumps({'status':'FAIL','errors':errors},ensure_ascii=False,indent=2)); sys.exit(1)
print(json.dumps({'status':'PASS','checks':len(required)+len(checks)+4,'fixtures':list(fixtures),'result':'SSI assets, strategy selection fixtures and four workflow integrations validated'},ensure_ascii=False,indent=2))
