# P007 — ai-powered-grammar-corrector

Finite rule-based sentence-initial explicit-pronoun present-auxiliary agreement correction with original offsets. Unsupported constructions remain unchanged. Empty text is accepted unchanged by the original API. Not a neural grammar model, paraphraser or fact checker; fixture meaning preservation is not universal semantic validation.

## Run locally

Use an existing Python 3.14 runtime; standard library only. No installs, network, models, accounts or keys are required. Run from this folder:

```text
python grammar.py "She are 32 years old."
python -B -m unittest test_grammar test_portable -v
```

API: grammar.correct(text). CLI emits JSON. API invalid arguments raise ValueError; the unchanged Python CLI may expose a traceback (nonzero exit), not a polished error envelope.

## Provenance and acceptance

Original source/test files are vendored byte-identically from Agent Learning Lab/p007-grammar. Tests contain synthetic educational phrases only; no external corpus or fixtures are needed.

Original acceptance: p007-unit, p007-cli. Original methods and assertions are unchanged. Additional test_portable cases characterize existing behavior, not new features or evidence of training. SOURCE-PROVENANCE.json is the exact artifact/source allowlist. Fresh local test receipts are kept outside the portable package. No new general-purpose AI model or custom UI is claimed.

## Rights and publication

No source LICENSE file was established for this selected component and the upstream README declares no license, so the standing house instrument is applied to this specifically selected pair by owner-delegated grant. Scope and per-file grants are in [docs/NOTICE.md](docs/NOTICE.md). Published as a public repository.

See [license scope and provenance](docs/NOTICE.md).
