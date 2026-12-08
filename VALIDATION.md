# Validation — 2026-12-08

- Windows, Python 3.12 standard library.
- `py -3.12 -m unittest discover -s tests -v`: **PASS, 4 tests**, covering regression detection, citation tampering, retry reliability and report output.
- `py -3.12 -m evalguard.cli`: **PASS**. Baseline 4/5, candidate 5/5, one fixed injection case, zero new regressions, tool retries 3/4 successful. See [report.json](results/report.json).
- No Promptfoo/DeepEval runtime or live LLM was executed. The canary is a harmless local test string.
