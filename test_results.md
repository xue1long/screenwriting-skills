# Test results

Command: `python tests/run_v1_8_0_all_regressions.py`  
Python: 3.14.3

- Package regression: **PASS**, 67/67 checks.
- SSI regression: **PASS**, 22 checks; fixtures: `mystery_twist`, `shoudao_60s`, `survival_hybrid`.
- Overall: **PASS**. Result JSON: `audits/V1.8.0_ALL_REGRESSION_RESULTS.json`.

The first run had one failure because the new README omitted the exact source-version phrase expected by the existing package check. The README was updated to state “正式系统 v1.8.0”; the complete suite was rerun and passed. These are offline package/fixture checks and do not prove runtime loading or real model behavior.
