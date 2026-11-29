# Ready compact database publication and deployment acceptance

Date: 2026-11-29  
Floor: 2,700,000  
Status: Kobe acceptance passed; public release upload and signaling cutover tracked separately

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

## Storage budget

The ready download is 43.99 GB decimal and the restored database was 45.99 GB. A 100 GB installation budget covers both. After successful startup and acceptance, deleting the downloaded chunks reclaims 43.99 GB. Existing databases must remain untouched until the replacement is proven.

## Production gate

Signaling must run the compact daemon in parallel first. Its current full/pruned database and daemon remain intact and continue collecting blocks as the backup. Consumer cutover for the pool, BCDA and public APIs occurs only after the compact node is synchronized and canonical hashes match. Rollback is switching those consumers back to the retained full node; no full database is deleted or overwritten.
