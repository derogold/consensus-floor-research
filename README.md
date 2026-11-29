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
The deterministic private package is complete and fully verified: 678,335,340
outputs, 620,750,520 spent key images, one consensus record and logical root
`84cce5cbedb29fce54a37a18402da45a0d396b8b1a198ce9dffe4f910bea5c17`.
The corrected output stream has complete byte equality against independent raw
reconstruction. Package and source hashes are published in
[the package receipt](docs/package-v1-verification.json).

A local-only compact daemon implementation synchronized from block 2,700,000 to
the live network, matched signaling and dego.bot.tips at block 2,999,333, restarted
cleanly, synchronized a fresh wallet and produced mining work. Its observed total
footprint after catch-up was 46.0 GB, including 43.9 GB immutable floor state and
2.1 GB post-floor RocksDB. See the
[compact node validation receipt](docs/compact-node-validation-2026-11-28.json).

Private Kobe acceptance now includes real isolated candidate mining, canonical rewind/rejoin and a genuinely competing-fork switch. Daemon changes stay local on Kobe for later integration into `development`, never `master`; production release/deployment remains separate.

## Public tools and performance

Source tools are in tools/snapshot. See [native build, reproduction and measured results](docs/native-performance.md). No blockchain datasets or floor release are published here. Historical private-handoff wording describes the data workflow, not repository visibility.

- [Compact wallet acceptance (2026-11-29)](docs/compact-wallet-acceptance-2026-11-29.md) — live receive/spend, random-output defect/fix, sweeps and restore evidence.
