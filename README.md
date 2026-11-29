# DeroGold consensus floor — RESEARCH

**Design and evidence. Production code lives in `derogold-core`.**

Goal: make a node starting immediately after block 2,700,000 suitable for safe mining and ordinary post-floor wallets, without changing transaction validity.

## Start here
- [Ready compact database and production acceptance](docs/ready-compact-database-2026-11-29.md) — authoritative publication, restore and deployment status.
- [Original floor handoff](docs/floor-2700000-handoff-status.md) — historical pre-release scope and evidence.
- [Development brief](docs/consensus-floor-delivery.md)
- [Snapshot format](docs/consensus-snapshot-v1.md)
- [Implementation acceptance criteria](docs/consensus-floor-acceptance.md)
- [Original node test skeletons](docs/implementation-test-skeletons.md)
- [Historical decisions and evidence](docs/consensus-floor-history-2026-11-27.md)

Later decisions in the ready-database record supersede earlier pre-release
status and storage assumptions. The historical documents are retained because
they explain the evidence and the decisions that led to the shipped path.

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

The compact daemon passed isolated mining, canonical rewind/rejoin, a genuinely
competing-fork switch, wallet receive/spend/restore and a full public restore.
The ready database is now public, the compact node is serving production pool
and BCDA traffic on signaling, and the original full node remains live as the
rollback target. The automatic restore path is integrated into `derogold-core`
`development` at `1b7af2a0bf910cacbce96006e644790418d49910`.

See the [compact node validation receipt](docs/compact-node-validation-2026-11-28.json),
[compact wallet acceptance](docs/compact-wallet-acceptance-2026-11-29.md) and
[final ready-database acceptance](docs/ready-compact-database-2026-11-29.md).

## Public tools and performance

Source tools are in `derogold-core/tools/snapshot`. See
[native build, reproduction and measured results](docs/native-performance.md).
Large datasets are published through the dedicated bootstrap releases and
`bootstrap.derogold.online`, rather than committed to this repository.

- [Compact wallet acceptance (2026-11-29)](docs/compact-wallet-acceptance-2026-11-29.md) — live receive/spend, random-output defect/fix, sweeps and restore evidence.
