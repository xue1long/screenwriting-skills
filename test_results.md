# Test results

Command: `python tests/run_v1_8_0_all_regressions.py`  
Python: 3.14.3

- Package regression: **PASS**, 70/70 checks (`audits/V1.8.0_REGRESSION_RESULTS.json`).
- SSI regression: **PASS**, 22 checks; fixtures: `mystery_twist`, `shoudao_60s`, `survival_hybrid`.
- Repository consistency: **PASS**, 25/25 checks; 38 Markdown links and 443 inline path references resolved, 0 broken links, 0 absolute paths.
- Overall: **PASS**. Result JSON: `audits/V1.8.0_ALL_REGRESSION_RESULTS.json`.

These are offline package, fixture, and document consistency checks; they do not prove Agent runtime loading, Skill invocation, or real model behavior. The full command is run twice consecutively during final verification and should leave no additional repository diff after the generated audit artifacts settle.
