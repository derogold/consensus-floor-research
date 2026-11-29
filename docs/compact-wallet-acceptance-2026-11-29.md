# Compact wallet acceptance — 2026-11-29

Status: **IN PROGRESS**. This receipt records public-chain transaction behavior and local verification evidence. It contains no wallet seed, private key, wallet file, or blockchain dataset.

## Environment

- Mainnet floor: 2,700,000.
- Two fresh wallets were created solely for this test and synchronized through an imported compact node.
- Initial compact-node binary was the final private-acceptance build recorded in `compact-node-validation-2026-11-28.json`.
- The corrected candidate binary SHA-256 is `c38c8b0eda3a22570c28ec1320212ea848a7922419fdda12a6561b2d6b00cabd`.
- Core implementation remains local and uncommitted on Kobe for later `development` integration. No production node received the compact-floor code.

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
- Reverse full sweep B→A: `249750c6993c4983df285de29fe0ef53466a7fa8e37bbd26dfb0d8a2a8289e59`, 17,101,110.00 DEGO submitted in one transaction with 100.00 DEGO fee. Confirmation is pending at this receipt revision.

## Remaining gates

- Confirm and unlock the B→A reverse sweep.
- Restore wallet A from its saved mnemonic into a clean wallet file, scanning from height 2,700,000 through the compact node; verify address, balance, incoming transfer and all outgoing transfers.
- Sweep the restored wallet to the operator-supplied integrated address; verify embedded payment-ID handling, confirmation, fee and final balances.
- Deploy and verify the separate opt-out for the mining node's periodic whole-database compaction scheduler. That option defaults on and can be disabled by JSON `automatic-db-compaction: false` or CLI `--automatic-db-compaction=false`; it does not disable RocksDB's required normal background maintenance.
