# DeroGold consensus floor — RESEARCH

**Design and evidence, not a working node implementation. Private research.**

Goal: make a node starting immediately after block 2,700,000 suitable for safe mining and ordinary post-floor wallets, without changing transaction validity.

## Start here
- [Current progress and handoff scope](docs/floor-2700000-handoff-status.md) — authoritative latest decisions.
- [Development brief](docs/consensus-floor-delivery.md)
- [Snapshot format](docs/consensus-snapshot-v1.md)
- [Implementation acceptance criteria](docs/consensus-floor-acceptance.md)
- [Historical decisions and evidence](docs/consensus-floor-history-2026-11-27.md)

Later decisions in the progress record supersede earlier research requirements. In particular: the existing archive is authoritative; no external archive is required. Data handoff does not wait for a full implementation test campaign.

## Repository boundaries
This repository owns the evolving design, evidence summaries and handoff plan. It does not contain production daemon code, a completed floor importer, wallet keys or blockchain database exports.

Implementation and codec code belong in [derogold-core](https://github.com/derogold/derogold-core). Large private datasets and receipts remain on Kobe. Website docs are presentation, not a substitute for this research record.

The original codec specification was merged in core PR #6 on 20 September 2026. These documents were extracted from Kobe's core-floor-plan branch at commit 0f3ff72d. Historical copies in core remain for provenance; do not treat them as the current research home.

## Progress
One of two historical transaction sections is verified: spent keys. The whole-source output comparison passed; the exact floor output export and independent check are next. This is 50% by section count, not a time estimate or mining-readiness claim.

The sole malformed spent-key entry was discovered during extraction, before the subsequent comparisons. Those comparisons found no new mismatches.
