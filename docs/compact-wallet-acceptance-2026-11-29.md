# Compact wallet acceptance — 2026-11-29

Status: **PASS**. This receipt records public-chain transaction behavior and local verification evidence. It contains no wallet seed, private key, wallet file, or blockchain dataset.

## Environment

- Mainnet floor: 2,700,000.
- Two fresh wallets were created solely for this test and synchronized through an imported compact node.
- Initial compact-node binary was the final private-acceptance build recorded in `compact-node-validation-2026-11-28.json`.
- The corrected candidate binary SHA-256 is `c38c8b0eda3a22570c28ec1320212ea848a7922419fdda12a6561b2d6b00cabd`.
- The compact-floor implementation and compaction control were subsequently committed and pushed to `derogold/derogold-core` `development`; exact integration evidence is recorded below. No production node received the compact-floor code.

## Receive and spend evidence

1. A fresh wallet synchronized to 100% through the compact node and received **17,101,512.00 DEGO** in mainnet transaction `1ab4c652b7a9d035a7457a89062c811d481271092543f473c6bf109f5e27479f`, confirmed at height 2,999,443. The wallet reported the full amount available and zero locked.
2. Pre-fix attempts to send 17,000,000.00 DEGO and 100,000.00 DEGO failed before submission. The daemon logged `extractKeyOtputIndexes failed` followed by `Invalid output index` while serving `/getrandom_outs`. Funds remained in the source wallet.
3. A 20,000.00 DEGO transfer succeeded before the fix as `50476d9d7a58ff411665c072f21b6a199ff0e4e41df8cf7343cc9790552949cb`, fee 100.00 DEGO, confirmed at height 2,999,447. This established that the defect was denomination/path dependent rather than a blanket inability to spend.

## Root cause and fix

`getRandomOutsByAmount` counted pre-floor outputs from verified `FloorState`, then passed every chosen global index to the legacy compact RocksDB lookup for `PackedOutIndex` and historical transaction rows. Those rows are intentionally absent for pre-floor history. Some output denominations happened to select resolvable post-floor indexes; others selected floor-only indexes and failed.

The local correction splits each random selection:

- pre-floor global indexes resolve directly from verified `FloorState` and retain unlock-time checks;
- only post-floor indexes use `PackedOutIndex` and extended transaction rows in RocksDB.

Regression evidence:

- direct floor-cache random-output test passed on the retained compact clone;
- pre-fix primary `/getrandom_outs` returned HTTP 500 for an eight-denomination request;
- patched clone returned four valid output keys for each of 8 denominations (`100` through `1,000,000,000` atomic units); response SHA-256 `10afac6b8aaa0bdd89ed4c937f466831a286be3620dc9f4f8405b3c0b03cd75e`.

## Post-fix live transactions

- 100,000.00 DEGO A→B: `c25395f22e2e8fe5005feae91eb472dfae8f938de3df3bdc36d6b599f501f503`, fee 100.00 DEGO, confirmed at height 2,999,448. The destination wallet showed both prior incoming transfers and 120,000.00 DEGO available.
- Full spendable sweep A→B: `2b65e21ec68fcc007efff9afe74d35dfe1d0197930f35cb7ef6807600630031e`, 16,981,210.00 DEGO delivered in one transaction with 100.00 DEGO fee, confirmed at height 2,999,450. The wallet's `send_all` left 2.00 DEGO dust in A.
- Reverse full sweep B→A: `249750c6993c4983df285de29fe0ef53466a7fa8e37bbd26dfb0d8a2a8289e59`, 17,101,110.00 DEGO in one transaction with 100.00 DEGO fee, confirmed at height 2,999,452.

## Phrase restoration and integrated address

A new wallet file was restored from wallet A's mnemonic with scan height 2,700,000. It reproduced the original address, synchronized to 100%, and reported 17,101,112.00 DEGO available: the 17,101,110.00 DEGO return plus the 2.00 DEGO dust retained by the earlier sweep. It recovered both incoming transactions and all three prior outgoing transactions with matching hashes, heights, amounts and fees.

The restored wallet then accepted the operator-supplied integrated address without asking for a separate payment ID, proving embedded-payment-ID decoding; the restored history recorded payment ID `7d78a80bc260ec303d3a1ab7686d234896d49792fb8cf5970a56848433531faf`. `send_all` selected 17,101,110.00 DEGO, paid 100.00 DEGO and delivered 17,101,010.00 DEGO as `bcd314a66e40a419f4ef203e073c04ec348e9396a075defcbdbc04d22b322117`, confirmed at height 2,999,454. Wallet A retained 2.00 DEGO dust.

## Mining-node compaction control

A separate production-safe opt-out was added to the signaling compatibility source for later `development` integration. The option defaults on and is exposed as JSON `automatic-db-compaction: false` and CLI `--automatic-db-compaction=false`. It prevents the daemon's expensive periodic whole-database scheduler thread from starting, while retaining manual `compact_db start` and RocksDB's required normal background maintenance.

The signaling mining daemon was cut over to image `derogold-core-daemon:no-auto-compaction-20261129`, binary SHA-256 `7811c4f363cf8319dd33f47f9b2a9502241d84095d83b04f3247046a2a98af98`. Startup logged `Automatic periodic DB compaction is disabled by configuration`; RPC remained synchronized at height 2,999,455 with zero pool transactions, the container had zero restarts, and the pool continued accepting valid shares. A later stability check found height 2,999,457, zero pool transactions, two outgoing and two incoming peers, zero container restarts, and 29 accepted pool shares in 30 seconds. The prior container, image, config and executable rollback script are retained under `/data1/derogold-core-build/deployments/no-auto-compaction-20261129/`.

## Final verification

- Direct floor-cache random-output regression: PASS.
- Patched eight-denomination `/getrandom_outs` probe: PASS.
- Live receive, 20k transfer, 100k transfer, full A→B sweep, full B→A sweep, phrase restore and integrated-address sweep: PASS.
- Preparation suite after the changes: 54 tests PASS.
- Integration checkout build: PASS. CTest `CryptoTest` and `ReleaseCompatibilityTest`: 2/2 PASS. Current preparation suite: 53/53 PASS.
- `derogold/derogold-core` `development` was fast-forwarded from `08418c85cfef3426f2093dad8779c5b7cd9aa23d` to `0a05bbd1d46bfcaf2d82aa8fc272e4689c9678c5`; fetch-after-push verified the remote exact head.
- Compact-floor activation commit: `a91370fc`; configurable automatic compaction commit: `0a05bbd1`. No compact-floor code was deployed to production by this integration step.
