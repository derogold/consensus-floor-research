# Ready compact database publication and deployment acceptance

Date: 2026-11-29 to 2026-11-30
Floor: 2,700,000  
Status: public release, Kobe restore acceptance and signaling production cutover passed

This is the authoritative deployment status for the floor-2,700,000 work. The
older handoff and acceptance documents remain useful design history, but their
pre-publication status lines are superseded here.

Machine-readable summary:
[`ready-compact-database-production-2026-11-30.json`](ready-compact-database-production-2026-11-30.json).

## Decision

The 61.30 GB floor-state package remains the reproducible source artifact, but reconstructing its 678,335,340 output rows and 620,750,520 spent-key-image rows into RocksDB is not the normal node deployment path.

The one full builder run showed why: the row importer produced high write amplification and the exact 1,299,085,860-row readback added hours of work after package hashes and ordering had already proved the input. That readback was retained once as builder acceptance and completed successfully with a resumable 24-worker verifier. It is not a user deployment gate.

Normal deployment now uses a cleanly closed ready compact database. Users download verified chunks, concatenate them as a stream, verify the whole archive while extracting into a private staging directory, and activate the directory atomically. No database-row reconstruction and no duplicate 44 GB archive file are required.

## Ready database identity

- format: `derogold-ready-floor-db-v1`
- core revision: `78a4708de8fc0feb989582942b08b009ed5424ae`
- floor height: `2,700,000`
- floor anchor hash: `088438ac255023638252a926c0ff4177a90224a90453d5764902d1f844e3394c`
- floor logical state root: `84cce5cbedb29fce54a37a18402da45a0d396b8b1a198ce9dffe4f910bea5c17`
- snapshot top: `2,999,561`
- snapshot top hash: `4e511b37af2e177c9a3f517e4a543c8f4be3323364f38de36a1c295319aafad1`
- archive: `derogold-floor-db-h2999561.tar.zst`
- archive bytes: `43,986,181,779`
- archive SHA-256: `a98087f82d7e4a64f10db64d39fe300515312ed6a333ff9b0cbf4573b70a27c7`
- release chunks: 41, each at most 1 GiB
- restored data bytes on Kobe: `45,986,167,255`
- required top-level layout: `DB/` and `floor-state/`

The source node was explicitly stopped and cleanly closed before archiving. Lock files and log/WAL files were not shipped. The archive stores the ready database layout, not the source floor-state rows.

## Kobe restore acceptance

The archive was split and each chunk hashed. A clean restore then:

1. verified all 41 chunk sizes and SHA-256 digests;
2. verified the concatenated archive size and SHA-256 while streaming;
3. extracted into a new private staging directory;
4. atomically renamed staging to the final `node/` directory;
5. cold-opened the database with the pinned daemon image;
6. loaded 678,335,340 outputs and 620,750,520 spent key images;
7. resumed from chain top 2,999,561 and synchronized to the live network; and
8. matched three independent compact reference nodes at canonical height 2,999,581, hash `010da866ef06aec832c7e847444977b9c1d7e577fa2532db6fe20fb53f607137`.

The first restore completed in 14 minutes 11 seconds on Kobe. The exact public helper completed a second clean streaming restore in 16 minutes 53 seconds, including its filesystem durability flush, before daemon startup and hash comparison.

## Publication layout

Normal user deployment:

- GitHub release `ready-floor-db-h2999561-v1` is primary.
- `https://bootstrap.derogold.online/ready-floor-db-h2999561-v1/` is the fallback.
- repository scripts download resumably, verify chunks, stream extraction, refuse an existing destination and atomically activate the result.

Reproducibility route:

- GitHub releases `floor-2700000-outputs-v1` and `floor-2700000-key-images-v1` remain primary for the source package.
- `https://bootstrap.derogold.online/floor-2700000-v1/` remains its fallback.
- the source package is described below the ready database on the public page and is not recommended for routine deployment.

Publication verification passed on both mirrors. GitHub contains all 42
expected assets: 41 archive chunks plus `ready-db-manifest.json`, totalling
43,986,190,622 bytes including the manifest. The bootstrap mirror serves all
41 chunks and passed external range requests. The normal restore helper uses
GitHub first and the bootstrap host as fallback.

## Storage budget

The ready download is 43.99 GB decimal and the restored database was 45.99 GB. A 100 GB installation budget covers both. After successful startup and acceptance, deleting the downloaded chunks reclaims 43.99 GB. Existing databases must remain untouched until the replacement is proven.

## Production acceptance

Signaling completed the parallel-node cutover on 30 November 2026:

- `derogold-core-daemon` runs the compact database on RPC 7979 and P2P 42079;
- `derogold-full-backup-20261130` keeps the original 132,338,669,358-byte full
  database live on loopback RPC 17979;
- neither container restarted or recorded an OOM kill during acceptance;
- both nodes advanced to height 2,999,608 and matched canonical block
  2,999,607, hash
  `4485214af1cfe3ce4851d21ad6df93e5d0e149592a6c21a242fe6e9a830b2ce2`;
- the pool accepted 214 shares after final readiness with zero daemon transport
  errors; and
- BCDA stored block 2,999,607 with the same hash and zero errors.

The old production container remains stopped as
`derogold-core-daemon-rollback-pre-floor-20261130`. The full database was not
overwritten. A tested rollback script switches production back to that retained
node if required.

## Development integration

The automatic ready-database startup path is on `derogold-core` `development`
at `1b7af2a0bf910cacbce96006e644790418d49910`.

- Height 2,700,000 is the default for a fresh data directory.
- `--sync-from-height=0` retains the traditional full-history path.
- Existing non-empty data directories are refused by automatic restore and are
  never replaced.
- The packaged helper verifies every pinned chunk, uses GitHub first, falls
  back to the bootstrap host, streams extraction and activates by rename.
- Its cache now survives interruption safely so the active partial chunk can
  resume. Symlinks, foreign ownership and non-directory cache paths are
  rejected.

Verification on the exact development head: full release build passed, CTest
2/2 passed, 53 preparation tests passed, cache resume/path-safety tests passed,
and an existing non-empty data directory was refused with its sentinel file
unchanged.
