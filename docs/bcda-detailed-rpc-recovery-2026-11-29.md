# BCDA detailed RPC recovery — 2026-11-29

Status: **PASS**.

## Failure

The signaling BCDA collector repeatedly received HTTP 403 from `/queryblocksdetailed`:

`You do not have permission to access this method. Please relaunch your daemon with --daemon-mode=explorer to access this method.`

The live JSON already had legacy `enable-blockexplorer-detailed: true`, so this was a daemon compatibility regression rather than an operator configuration omission.

## Root cause and correction

The legacy detailed-explorer key was collapsed to ordinary `explorer` mode while `/queryblocksdetailed` still required `RpcMode::AllMethodsEnabled`. Ordinary explorer therefore could not serve the endpoint.

The final correction deliberately avoids another RPC mode: `/queryblocksdetailed` now requires `RpcMode::BlockExplorerEnabled`, alongside the other explorer endpoints. The obsolete `enable-blockexplorer-detailed` parser alias was removed. Signaling now uses only `daemon-mode: explorer`; both legacy explorer keys were removed from its JSON.

Development commits `c247a2a35e9c46a7172ed89591e5824c5aaa5cd7` and `ae33a5d79f2104d4a3f50296630ace54150b567b` implement that final design. Remote `development` exact head was verified at `ae33a5d7`.

## Verification and signaling cutover

- Full incremental build: PASS.
- CTest: 2/2 PASS.
- Ordinary explorer config probe resolved `daemon-mode: explorer`; the removed detailed alias alone leaves standard mode.
- Final candidate binary SHA-256: `b548bf679262fb8690dc9371e324cc57083327c043aeb24f75cc3322c897433e`.
- Final signaling image: `derogold-core-daemon:explorer-rpc-clean-20261129`, image ID `sha256:1473b1874733be9e471d5bc24cb540be23a91cb4f449bac67864b872cf5454cc`.
- The cleaned config resolves `daemon-mode: explorer` and `automatic-db-compaction: false`; neither legacy explorer key remains.
- After cutover the daemon reached synchronized height 2,999,466 with zero restarts.
- BCDA resumed collection, saved 2,286 blocks through block 2,999,465, and emitted no new 403 after the replacement daemon became ready.

Replacement containers and artifacts are retained under `/data1/derogold-core-build/deployments/` on signaling, including the final `explorer-rpc-clean-20261129` deployment.

## Existing data boundary

The signaling database still reports that full block data below height 2,993,798 was removed by its historical pruning period. This fix restores detailed RPC access to data that exists; it does not recreate already-deleted historical block bodies. BCDA had already progressed beyond that boundary and successfully caught up to the current tip.
