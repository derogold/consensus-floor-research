# DeroGold consensus floor — RESEARCH

**Design and evidence, not a working node implementation. Private research.**

Goal: make a node starting immediately after block 2,700,000 suitable for safe mining and ordinary post-floor wallets, without changing transaction validity.

## Start here
- [Current progress and handoff scope](docs/floor-2700000-handoff-status.md) — authoritative latest decisions.
- [Development brief](docs/consensus-floor-delivery.md)
- [Snapshot format](docs/consensus-snapshot-v1.md)
- [Implementation acceptance criteria](docs/consensus-floor-acceptance.md)
- [Node test skeletons — not yet run](docs/implementation-test-skeletons.md)
- [Historical decisions and evidence](docs/consensus-floor-history-2026-11-27.md)

Later decisions in the progress record supersede earlier research requirements. In particular: the existing archive is authoritative; no external archive is required. Data handoff does not wait for a full implementation test campaign.

## Repository boundaries
This repository owns the evolving design, evidence summaries and handoff plan. It does not contain production daemon code, a completed floor importer, wallet keys or blockchain database exports.

Implementation and codec code belong in [derogold-core](https://github.com/derogold/derogold-core). Large private datasets and receipts remain on Kobe. Website docs are presentation, not a substitute for this research record.

The original codec specification was merged in core PR #6 on 20 September 2026. These documents were extracted from Kobe's core-floor-plan branch at commit 0f3ff72d. Historical copies in core remain for provenance; do not treat them as the current research home.

## Progress
The floor-only output export is complete: 678,335,340 records, 63,763,521,960
bytes before compression. Canonical sorting and the full structural check have passed.
Independent reconstruction from raw archived blocks is running; complete output
equality has **not** been established yet. The spent-key section retains its
previous full-stream comparison proof.

The reward and difficulty windows have been checked, a candidate consensus
record has been assembled, and bounded-memory root hashing matches the existing
core golden vector. Synthetic rejection fixtures and explicit node-development
test skeletons are available. No final manifest, approved root or floor package
is ready yet. These are milestone facts, not a mining-readiness percentage.

A pre-activation transaction-list difference was traced to the existing
historical validation rules, and the reconstruction tool was corrected. No
archive data or daemon consensus rule was changed. Detailed evidence, corrections
and remaining work are in the progress document above.

## Public tools and performance

Source tools are in tools/snapshot. See [native build, reproduction and measured results](docs/native-performance.md). No blockchain datasets or floor release are published here. Historical private-handoff wording describes the data workflow, not repository visibility.
