# Handover test files

Scripts are copies of the Round 7 and affiliate QA scripts. They expect the site checkout at `/workspace` and a local server at `http://127.0.0.1:8765/`.

- `scripts/round7-qa.py` — Round 7 functional checks. The file-count assertion still expects 50 and is stale.
- `scripts/round7-axe-links.py` — axe and internal link checks. Needs axe-core at `/tmp/vyrovant-audit/node_modules/axe-core/axe.min.js`.
- `scripts/round7-shots-export.py` — Round 7 screenshot and legal-markdown export helper.
- `scripts/affiliate-qa.py` — affiliate default-state checks. Run on the affiliate branch.
- `scripts/affiliate-safety-qa.py` — allowlist, disclosure, and Amazon price checks. Run on the affiliate branch.

Results are in `results/`. Screenshots are in `screenshots/`.

See `handover/README.md` for how to run the suite and for the known stale file-count expectation.
