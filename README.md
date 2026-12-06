# Verified Engineering Audit Lite

**English** · [العربية](docs/README.ar.md) · [Español](docs/README.es.md) · [简体中文](docs/README.zh-CN.md)

A free, focused skill for **one static function-contract review**. Compare a small function with its supplied behavioral contract, cite the source, and separate a supported code observation from a test that still needs to run.

For developers and small web/software agencies preparing an inspectable client handoff. Lite contains original English instructions and a synthetic example; it does not include the full commercial reference library.

[English product guide](https://medenh.github.io/verified-engineering-audit-lite/) · [Full product on Gumroad](https://ahmediscape.gumroad.com/l/verified-engineering-audit?utm_source=github&utm_medium=repository&utm_campaign=engineering_lite&utm_content=readme_en)

## Inspect the free example

1. Read the [stock-gate contract](skills/verified-engineering-audit-lite/examples/contract.md).
2. Inspect the [tiny Python function](skills/verified-engineering-audit-lite/examples/stock_gate.py) as text.
3. Ask for a static review with source locations, contract reasoning, boundary cases and remaining unknowns.
4. Compare your reasoning with the [worked static review](skills/verified-engineering-audit-lite/examples/worked-review.md).

The example is fictional teaching material. Its worked review is static: **the function and proposed tests were not executed**. No accuracy benchmark or production result is claimed.

Example request:

> Use Verified Engineering Audit Lite to review this function against its contract. Keep the review static, cite relevant lines, and label proposed tests as unexecuted. Do not patch files or expand the task into a whole-product audit.

For a real task, provide the function or small diff, the expected behavior, allowed input domain and relevant caller context. A manual review can use the same method without an AI assistant.

## Use the skill locally

Copy the complete [`skills/verified-engineering-audit-lite`](skills/verified-engineering-audit-lite) folder into the applicable project folder:

| Host | Project destination | Explicit invocation |
|---|---|---|
| Codex | `.agents/skills/verified-engineering-audit-lite/` | `$verified-engineering-audit-lite` |
| Claude Code | `.claude/skills/verified-engineering-audit-lite/` | `/verified-engineering-audit-lite` |

These are local filesystem setup instructions, not a claim of native installation or evaluation on every host/account. You need a host that can read the supplied files. Lite has no runtime helpers, network connection, account connector or installation script; Python execution is unnecessary for the static example. AI-host access is separate.

## Choose by the client task

| Need | Free Lite | Full Verified Engineering Audit 0.2.0 |
|---|---|---|
| Inspect one small function against an explicit contract | Static source-backed review and an original worked example | Focused engineering route, including code review and debugging |
| Broader engineering handoffs | Outside this sampler's scope | 10 engineering workflow references: reviews, debugging, incidents, release readiness, tests, system design, ADRs, documentation, technical debt and standup |
| Formal product/security audit records | No audit bundle, readiness score or certification | Instructions for 23 audit domains and scoped AUDIT/FIX/RETEST/DIFF work, with evidence/readiness gates |
| Local record validation and reporting | None | Python helpers, 15 JSON schemas and supporting assets |
| Core language | English instructions; short Arabic, Spanish and Chinese project summaries | Mainly Arabic instruction/reference library; JSON keys/enums are English |

[Full product details on Gumroad](https://ahmediscape.gumroad.com/l/verified-engineering-audit?utm_source=github&utm_medium=repository&utm_campaign=engineering_lite&utm_content=readme_en).

The full helpers require Python 3.9+ and supported POSIX safe-I/O features. They create/validate evidence records and render reports; they do not automatically scan a project or execute its commands. All 10 engineering and 23 audit complete support rows remain instruction-only, with narrow measured subscopes reported separately. Recorded 55 local helper/integration cases are **not 55 model evaluations**. Neither version guarantees defect discovery or production readiness. Web3, IoT and ICS are outside the full release's support.

## Full kit: choose your checkout

The full **Verified Engineering Audit** is available on [Payhip](https://payhip.com/b/mEBy4?utm_source=github&utm_medium=repository&utm_campaign=agency_handoffs_dec2026) or [Gumroad](https://ahmediscape.gumroad.com/l/verified-engineering-audit?utm_source=github&utm_medium=repository&utm_campaign=agency_handoffs_dec2026). Both offer **US$49 Single** (one named user) and **US$149 Agency / Team** (up to five internal users in one organization), before any applicable checkout taxes.

The same functional kit is included in both tiers; the license covers finished client deliverables, not redistribution of the reusable library. **The full kit's core instructions and references are mainly Arabic.** The English Lite example lets you inspect the approach before deciding whether the broader library fits your work. AI-host access is separate.

## License and scope

This original Lite sampler is [MIT licensed](LICENSE), including commercial reuse with the required notice. The full package has separate commercial terms and is not included in the Lite license. No paid reference library, native conversation logs, account data or full-package evidence archives are included here.

Lite is a scoped code-reading aid, not a security audit service or certification. A static prediction is not an executed test. A suggested repair is not a verified fix. This is an independent product, not endorsed by OpenAI, Anthropic or another host vendor.

Related free resources: [Arabic Landing Page Kit Lite](https://github.com/medenh/arabic-landing-page-kit-lite) · [Google Ads Workflow Kit Lite](https://github.com/medenh/google-ads-workflow-kit-lite).
