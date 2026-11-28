# Floor-node acceptance skeletons

Status: NOT RUN. No floor importer/node exists in this handoff. These tests are
for implementation and activation, not prerequisites to delivering private data.
Use isolated databases and test keys; never live wallets or production mining.

## Harness inputs
- Immutable approved package + expected network/genesis/H/anchor/logical root.
- Full archive reference and fresh floor-node under test, same core revision.
- Recorded raw post-H block batches and an identical supplied mempool.
- Test-owned wallet seeds and an isolated mining network for generated spends.
- Per-test JSON receipt: source commit, fixture SHA-256, exact commands, observed
  results, exit codes, and PASS/FAIL/NOT_RUN. Missing adapters mean NOT_RUN.

## FLOOR-IMPORT-01: import and restart
Given empty staging DB and package; import, read all logical state back, calculate
root and compare to approved root. Restart. Assert metadata remains H=2700000,
consensus_valid_from=2700001 and same root; the original DB path is untouched.
Repeat interruption immediately before and after each durable import phase.
Assert no partial staging state becomes active. Mutate one chunk byte and assert
rejection before activation. Wrong genesis/anchor/root must also reject.

## FLOOR-SYNC-01: replay post-floor blocks
Feed both nodes identical recorded blocks starting H+1. At every block assert
same accept/reject, tip hash, cumulative work, next difficulty and emission total.
Include an invalid-parent block and assert neither node changes its accepted tip.
Assert the floor node neither requests nor advertises unavailable pre-floor data.

## FLOOR-MINE-01: mine safely
At identical parent and mempool, obtain templates from both nodes. Compare reward,
transaction selection under deterministic ordering, difficulty and consensus
header fields, excluding legitimate nonce/template randomness. Solve a floor
node template on the isolated network. Submit it to the unchanged full node;
assert acceptance and resulting tip parity. Test across relevant fork boundaries.

## FLOOR-WALLET-01: ordinary post-floor wallets
Create test-wallet outputs above H. Scan from H on both nodes; assert equal
balance and owned output set. Restore from the same test seed and repeat. Spend
test funds using the floor node and assert unchanged full-node acceptance. Include
rings with pre-floor decoys; indexes/keys must resolve without raw old blocks.

## FLOOR-REJECT-01: invalid spends
Submit fixtures with spent/duplicate key images, missing ring members, invalid
signatures and locked outputs. Assert both nodes reject with the expected error
class and neither mutates accepted state. Missing historical raw data must never
trigger a permissive validation fallback.

## FLOOR-REORG-01: boundary and persistence
Supply a higher-work branch whose fork point is strictly above H; assert archive
and floor parity, then restart. Supply a branch requiring rollback through H;
assert explicit floor-boundary refusal, unchanged snapshot state and successful
restart. Assert wallet requests below H report archive-required rather than
silently skipping history.
