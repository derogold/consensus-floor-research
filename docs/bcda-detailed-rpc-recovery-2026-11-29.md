# BCDA detailed RPC recovery — 2026-11-29

Status: **PASS**.

## Failure

The signaling BCDA collector repeatedly received HTTP 403 from `/queryblocksdetailed`:

`You do not have permission to access this method. Please relaunch your daemon with --daemon-mode=explorer to access this method.`

The live JSON already had legacy `enable-blockexplorer-detailed: true`, so this was a daemon compatibility regression rather than an operator configuration omission.

## Root cause and correction

The legacy detailed-explorer key was collapsed to ordinary `explorer` mode. `/queryblocksdetailed` requires `RpcMode::AllMethodsEnabled`, but ordinary explorer mode only selects `RpcMode::BlockExplorerEnabled`.

Development commit `6d82f8f278cfa9c8a07375eb34b068f4fa4638ae` restores a distinct `explorer-detailed` mode, maps legacy `enable-blockexplorer-detailed: true` to it, and selects `AllMethodsEnabled` for the RPC server. The correction was pushed to `derogold/derogold-core` `development` and the remote exact head was verified.

## Verification and signaling cutover

- Full incremental build: PASS.
- CTest: 2/2 PASS.
- Legacy JSON migration probe dumped `daemon-mode: explorer-detailed`.
- Candidate binary SHA-256: `08ce0e9f55f792f597cd1d1c935b90be45a9dabe3b2590aeff60582a25d15079`.
- Signaling image: `derogold-core-daemon:bcda-detailed-rpc-20261129`, image ID `sha256:47c25a4092b2a31a7a5162f7bdf80830c563d52f5a2b74a066cab70d505b3984`.
- The retained config still resolved `automatic-db-compaction: false` and now resolved `daemon-mode: explorer-detailed` before cutover.
- After cutover the daemon reached synchronized height 2,999,466 with zero restarts.
- BCDA resumed collection, saved 2,286 blocks through block 2,999,465, and emitted no new 403 after the replacement daemon became ready.

The replaced container is retained as `derogold-core-daemon-rollback-20261129-bcda`; rollback material is under `/data1/derogold-core-build/deployments/bcda-detailed-rpc-20261129/` on signaling.

## Existing data boundary

The signaling database still reports that full block data below height 2,993,798 was removed by its historical pruning period. This fix restores detailed RPC access to data that exists; it does not recreate already-deleted historical block bodies. BCDA had already progressed beyond that boundary and successfully caught up to the current tip.
