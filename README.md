# Digital Product Radar

Research and rank digital product opportunities using evidence, commercial feasibility and a 100-point rubric.

**Version 0.2.0 — development frozen; independent certification pending.**

## Example
Input: Identify five digital products for sneaker and sports card resellers with a $25 maximum startup budget.

Output: The same-chat research audit ranked a maximum-buy calculator at 37/100, grading ROI at 36/100, inventory aging at 32/100, tax records at 29/100 and release planning at 19/100. All were rejected for immediate investment because demand and competitive advantage were unverified. See [research example](examples/reseller-research.md) and [testing status](TESTING.md).

## Installation
- ChatGPT: the author has created a private plugin and confirmed installation. Other users need their own compatible skill import or plugin packaging workflow; the public source alone does not grant access to the private plugin. Import the `digital-product-radar` folder where supported.
- Codex: copy the `digital-product-radar` folder into a supported skills directory, e.g. `.agents/skills/` in your project, then restart or refresh the client if required. Request digital product opportunity research or explicitly select the skill.
- Claude Code: copy the folder into `.claude/skills/` in your project and invoke the skill or request matching research. These installation paths are guidance, not verified cross-platform tests.

## Files
- `digital-product-radar/SKILL.md`: frozen V0.2 skill.
- `archive/v0.1/SKILL.md`: original skill.
- `examples/`: actual prior research example, with limitations.
- `tests/`: historical same-chat audits and reproducible arithmetic checks.
- `TESTING.md`: acceptance protocol and outstanding tests.
- `CHANGELOG.md`: revision history.

Run `python tests/check_arithmetic.py` with Python 3; no dependencies or network needed. This verifies arithmetic only, not research accuracy or skill invocation.

No earnings guarantees. No license has been selected; public visibility does not itself grant reuse rights.
