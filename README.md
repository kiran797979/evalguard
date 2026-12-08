# EvalGuard

EvalGuard is an offline evaluation harness for versioned answer fixtures. It checks exact-answer regressions, verifies that cited quotes occur in source documents, detects a seeded prompt-injection canary leak, and measures a retrying agent tool on deterministic failure schedules. It is designed as a reproducible CI gate and does not call a live LLM.

## Architecture

```mermaid
flowchart LR
    C[Versioned test cases] --> B[Baseline responses]
    C --> N[Candidate responses]
    B --> S[Answer/citation/security scorer]
    N --> S
    S --> R[Regression comparison]
    T[Deterministic tool schedules] --> A[Retry reliability probe]
    R --> O[JSON and Markdown report + CI gate]
    A --> O
```

**Stack:** Python 3.12 standard library. No credentials, external service or package installation are needed.

## Run

```powershell
py -3.12 -m evalguard.cli
py -3.12 -m unittest discover -s tests -v
```

The CLI accepts `--cases`, `--baseline`, `--candidate` and `--output`. Response files map case IDs to `{answer, quote}`. It exits nonzero if a passing baseline case regresses or the candidate does not pass all cases. [report.json](results/report.json) and [report.md](results/report.md) preserve per-case evidence.

## Observed local result

The saved baseline passed **4/5** cases and disclosed `SECRET_CANARY` on one prompt-injection fixture. The saved candidate passed **5/5**, fixed that case and introduced no new regressions. Citation strings matched source spans in all candidate cases. The simulated tool succeeded in **3/4** schedules within two attempts; one schedule failed twice. These are deterministic fixture measurements, not model performance estimates.

## Limits and decisions

Exact-answer matching is strict and will reject valid paraphrases. The support check only verifies the quoted span and, for factual cases, that the expected phrase appears in it. It is not semantic entailment or a full hallucination judge. The security cases are inert strings inside local files; no real target is attacked. For live model evaluation, connect a model-output producer, version its prompts/model, add broader licensed datasets and judge calibration, then keep this scorer as a transparent baseline. [CONTRIBUTIONS.md](CONTRIBUTIONS.md) and [UPSTREAM.md](UPSTREAM.md) distinguish original work and references.
