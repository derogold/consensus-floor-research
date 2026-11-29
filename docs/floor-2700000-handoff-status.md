# Mainnet floor 2,700,000 — private research handoff, 28 November 2026

> **Historical checkpoint.** Publication, public restore and signaling
> production acceptance are complete. See
> [Ready compact database publication and deployment acceptance](ready-compact-database-2026-11-29.md)
> for the current status. The pre-release constraints below are retained as the
> original handoff record.

State is immediately after block 2,700,000; the first block to validate is 2,700,001. DeroGold’s archive is the source of truth. A later checkpoint of the same database is a useful cross-check, not an independent chain history. For the final extraction check, derive the same logical records by a separate path from archived blocks. No outside archive is required. No public floor release or activation is authorized.

## Latest summary
- Corrected output export passed full independent comparison; the original export remains different at the eight documented miner transaction hashes.
- Deterministic private package assembly and full byte/structure/root verification passed: 1,301 chunks, 678,335,340 outputs, 620,750,520 key images and one consensus record.
- Public hashes and verification receipt: `package-v1-verification.json`. No blockchain data published.
- Fresh database importer, H+1 execution and mining/wallet/reorg acceptance remain NOT RUN. Package verification is not node acceptance. Core implementation remains local for eventual development-branch integration.

Earlier sections retain the evidence trail, including corrected assumptions.
Use the later dated findings and this summary for current status.

## Measured progress
One of the two historical transaction sections is verified (50% by file count, not elapsed effort or consensus readiness).
- Spent keys: 620,750,520 records (27,313,022,880 canonical bytes). Excluded 2,693,311 later records in the advanced archive. Complete decoded streams matched. One malformed legacy entry had already been found during extraction, before the comparison; its height 225,948 was established by raw transaction evidence and the reverse index. Permit only that exact entry/value. Zero new mismatches. Receipt SHA-256: 10fc37ffaab92a43ceb73115e7fe90e42fd107193548ae80104aea79901f1bd4.
- Outputs: all 679,101,822 source key/value rows matched the corresponding archive rows, including records after the floor. This establishes source-row agreement, not cutoff selection, canonical ordering or completeness of an independent raw-block reconstruction. No new output mismatch. Across the two comparisons: 1,299,852,342 records; these are two different row types and scopes.
- Spec: DGSTATE1 identifies logical state independently of packaging. Anchor, record layout, ordering, limits and rejection rules are documented in consensus-snapshot-v1.md and consensus-floor-acceptance.md. Repackaging invariance vector and cryptotest passed.
- Boundary evidence: header continuity at H-1/H/H+1; timestamp rule passed for the 51 checked blocks through H+1. Reconstructed H+1 difficulty 7,339,552 matches the chain. The later H+2 work and emission checks are recorded on Kobe; the calculated H+2 emission equals the archived supply delta (487,012,025 atomic units). An emission match alone does not verify full miner payout.
- Historical fixture at 225,948: nine miner outputs total 1,160,415,823 atomic units; fees 3,300; payout less fees and supply delta both give 1,160,412,523. These are bounded checks, not proof of every record.

## Next work and stopping rule
1. Select all outputs created through H inclusive, including spent decoys. Order numerically by amount and global output index. Check targeted boundary and exceptional cases during extraction.
2. Once, compare the complete canonical output section against a separately derived archive-block stream. Record counts, bytes, hashes, source lineage, tool revisions and reproducible commands. Investigate historical examples if they explain a discrepancy.
3. Assemble both verified sections plus anchor/required consensus context, manifest, logical root and package checksum. Deliver privately. Until then there is no completed floor package or final root.

Leo narrowed the **data handoff**: no extended sync/mining/wallet test campaign as a prerequisite to delivering the files. Keep the acceptance criteria for implementation. Before activation, a fresh floor node must sync to the archive chain and mine blocks accepted by an unchanged full node; a home user must be able to receive, restore and spend post-floor funds. Legacy recovery is via a full archive scan and optional self-payment. Pre-floor coins do not expire. No user funds needed in tests.

## Evidence and separate operations
Kobe evidence directory: /data-nvme3/private-floor-research-2700000. See floor-evidence-receipt-v1.json, archive-v6.result, images-archive-v6.log, output-compare-v2.log/.exit/.sha256 and the boundary fixture scripts. From that directory run sha256sum -c output-compare-v2.sha256 to verify the saved output comparator receipt. See consensus-floor-history-2026-11-27.md for extraction lineage and repair details.

Public bootstrap (separate deliverable): the DB archive ending at block 2,973,819 restored and caught up to the matching reference hash at 2,999,033. Published and checked by external byte-range request; old public file removed and retained privately for rollback. Leo cancelled the redundant second offline restore. The live private archive status endpoint has timed out; last detected block is not a verified current tip. Saved checkpoint reads remain usable. Automated Telegram notifications were muted; status is on request.

## Cutoff exporter implementation progress — 28 November 2026

Local development source: `core-floor-plan/tools/snapshot/` on Kobe (not yet committed/published). Added strict archive key/value decoders, a sorted transaction-hash cutoff index, a read-only RocksDB exporter and a bounded-memory external sorter. These are preparation tools, not a floor-node implementation.

- Cutoff lookup built from the saved inclusive-height transaction stream: 31,263,053 unique hashes; 1,000,417,696 bytes; SHA-256 `f09dd59b157f5362c7ed022889a656aace3475dafe45863c50f7bd1d287cf7e9`.
- Decoder tests passed, including nine saved archive outputs matched to raw-block output keys/positions.
- Synthetic DB selection test retained the two included transaction hashes and excluded a third; exact DGOUT001 bytes matched. Height-boundary validation is tested separately in the cutoff-index builder. This is not an independent proof of the full transaction-height lookup.
- Bounded live checkpoint read: 1,000 outputs decoded and exported successfully.
- Full read-only export started in tmux `francis:floor-output-export`; receipts/logs are `floor-output-export.*` in the private evidence directory. It produces `outputs-h2700000.unsorted.partial`. A successful exit and checksum are required before sorting. No scheduler or notification job was created.
- External sorter tests passed for multi-run numeric ordering, integer boundaries, duplicate rejection, truncation, bad magic, empty input and overwrite refusal. Full-data sorting has not started.

Output absence from the cutoff hash set currently means exclusion; the independent raw-block comparison must catch missing pre-floor transactions. Do not interpret exporter success alone as completeness proof. No final package/root exists yet.

### Independent reconstruction tooling
Local core commits `b8032680` and `7a10d470` preserve the exporter/sorter and independent v1 transaction parser. A separate system-nettle Keccak helper now reproduces transaction identities: empty/abc known vectors pass, and all 12 transaction hashes in the saved height-225948 fixture match the block transaction list in order. Those transactions decode to 246 outputs. This is bounded fixture evidence only.

Remaining reconstruction dependencies: raw DB envelope decoding, version-aware block/parent-block traversal, miner transaction extraction, transaction-order verification, and per-amount global index assignment from genesis through H. Then compare complete canonical records. In particular, merge-mined block versions have a parent transaction before the chain miner transaction; searching for byte patterns is not an acceptable general parser.

### Genesis reconstruction comparison passed
The independent reader traversed saved checkpoint blocks 0–1,000 inclusive,
verified transaction IDs/order and reconstructed 73,492 outputs with global
indexes derived from chain order. Point lookup of every reconstructed record
matched the complete archived output value: 73,492 matches, zero mismatches.
This covers that range only; it is not a full-chain completeness claim.

Eight-run external sorting of the reconstructed sample passed. A separate
structural reader confirmed numeric ordering and gap-free per-amount indexes.
Sorted sample: 6,908,248 bytes; SHA-256
`d1e58aed5d1cf6f8914cd6bfcd05f598906c27cfc0ec6b9e13f13505e15797a5`.
Receipts: `rebuilt-first1001-compare.log/.exit`,
`raw-first1001-structure.json`, `raw-first1001-sort.log/.exit`.
An early parent transaction with version zero was observed and handled according
to the core BaseTransaction serialization; normal chain transactions remain v1.
Full reconstruction still needs a measured performance pass and historical-format
coverage before starting the complete comparison. Full cutoff export continues
separately in tmux.

### Full selection completed; independent reconstruction started
The cutoff exporter finished scanning 681,885,843 checkpoint output rows,
retaining 678,335,340 and excluding 3,550,503 rows absent from the cutoff lookup.
Unsorted output size: 63,763,521,960 bytes. At this update the wrapper is still
hashing the file; do not consume it until its exit receipt is zero and checksum
exists. This checkpoint count differs from the older 679,101,822-row source
comparison and must not be presented as the same source scope.

The 0–10,000 independent reconstruction trial produced 283,381 outputs, all
matching the archive exactly. Reconstruction took 24.48 seconds, maximum RSS
26,232 KiB. This early-chain sample does not estimate spam-era throughput.
Targeted reads at 22 heights passed across major versions 1–7, including upgrade
boundaries. Historical merge-tag lookup retains the first parsed tag even if
later metadata parsing fails; the independent reader now matches that existing
core behaviour. No consensus implementation was changed.

Full raw reconstruction is running in tmux `francis:raw-full-rebuild`, reading
blocks 0–2,700,000 inclusive from the preserved checkpoint. Logs:
`raw-full-reconstruction.log`, `raw-full-stream.log`, `raw-full-time.log`.
Completion: `raw-full-reconstruction.exit` must be zero, followed by the output
checksum receipt. Source/tool hashes: `raw-full-tools.sha256`. Output is private,
unsorted, and not a completed package. Any parser error stops the pipeline;
inspect the failing height before retrying to a new destination. No automatic
retry, scheduler or Telegram alerts were installed.

Disk sequencing: sorting the 63.8 GB export requires roughly 127.6 GB extra
for runs and sorted output; raw reconstruction adds roughly another 63.8 GB.
Do not start a second full sort without rechecking free space and deciding how
to retire verified temporary runs. Neither the source archive nor evidence
receipts are cleanup candidates.

### Comparison failure-path checks and sort gate
The exact archive comparator passed a valid reconstructed record and rejected
both a deliberately changed public key and a truncated record. Receipt:
`comparator-negative-tests.json`. This confirms it detects those injected
faults; it is not a substitute for the complete comparison.

Prepared `run-floor-output-sort.sh` in the private evidence directory. It
refuses to run without successful exporter exit/checksum receipts, checks the
expected byte size and requires room for both sort copies plus 70 GiB reserved
for ongoing reconstruction. It preserves intermediate runs, records tool hashes,
and runs the independent structural verifier after sorting. Shell syntax check
passed. It has not been started while the export checksum remains in progress.

### Cutoff export receipt and canonical sort started
The full exporter wrapper completed with exit 0. Unsorted section SHA-256:
`7265475ee7aa1a9bf5a79db0a44fed53fb5148368e41905ee8ea11f1881df88f`.
This checksum identifies the completed selection artifact, not a canonical
logical root or independently verified package.

The disk-gated sort was started in tmux `francis:floor-output-sort`. It creates
one-million-record runs, then merges numerically by amount/global index and
runs the separate structural verifier. Logs/receipts: `floor-output-sort.log`,
`floor-output-sort-time.log`, `floor-output-sort.exit`,
`floor-output-sorted-structure.json`. Both sorting and raw reconstruction remain
active; neither is reported complete merely because a partial file exists.

Packaging note: the current C++ reference logicalStateRoot constructs all
logical bytes in memory. At this dataset size that implementation is unsuitable
for production export; a streaming SHA-256 equivalent must be proven against
the existing cryptotest golden vector before calculating the final package root.
This is preparation-tool work, not a change to the frozen byte format.

### Reconstruction stop isolated: block 101,985
Full raw reconstruction stopped on transaction inclusion at height 101,985.
The envelope has four transactions and the block lists four hashes; three match
in order, but the first stored transaction hashes to
`10094bb3fed6c4db36856958dea684ec7779f6f74f51732b880b055053aa8c15`
while the block lists
`ecf9dbd36f2c80b3f1fbe2d46b692044414b66442018d4fffd088382457eb5fd`.
This is not merely reordered transactions. The core C Keccak implementation
independently produced the same stored-transaction hash as the nettle helper.
The stored transaction parses as v1 with 15 outputs; cause remains unresolved.
Do not skip this discrepancy or substitute the block-listed ID without proof.

Evidence retained privately: `inclusion-mismatch.json`,
`inclusion-mismatch-envelope.bin`, `inclusion-mismatch-tx.bin`,
`inclusion-mismatch-core-hash.txt`. Full reconstruction exit is 1; its partial
output is not verified. The cutoff-export sort continues independently.
Next investigate the transaction cache/output references and preserved source
lineage to distinguish stored-body divergence from a historical exception.

### Block 101,985 lineage and state cross-check
The same raw envelope is present byte-for-byte in the preserved older bootstrap
extraction, repaired bootstrap DB, and refreshed cutoff DB. Envelope SHA-256:
`6516f42377a601b2c1826a0f7102f6dc1578611561b8e1de7917b48d5e282b6c`.
Thus the discrepancy predates this cutoff exporter; these are related copies,
not independent histories. Receipt: `inclusion-mismatch-lineage.json`.
The transaction cache contains the stored-body ID at height 101,985/index 1;
the block-listed ID is absent from that cache. All 15 outputs decoded from the
stored body exactly match archived output values using its cached global
indexes. Receipt: `inclusion-mismatch-output-comparison.log`.
This establishes internal state agreement but does NOT resolve why the block
commits a different transaction ID or prove equivalent transaction validity.
No exception has been installed and reconstruction remains stopped pending a
justified resolution. Sorting remains safe to continue as preparation only.

### Historical inclusion rule explains the reconstruction stop
Source review found the existing rule: `Core.cpp` gates transaction-list
uniqueness, membership and exact order behind `BLOCK_BLOB_SHUFFLE_CHECK_HEIGHT`;
current `CryptoNoteConfig.h` sets it to 1,800,000. The original 2019 introduction
also gated it (then 1,600,000), well after block 101,985. Below that gate, core
validates and applies the supplied raw transactions; it does not enforce equality
with the block-listed transaction IDs. Therefore demanding that equality at
101,985 was a reconstruction-tool error, not evidence of a newly damaged archive.
The existing archive state/output checks remain consistent with raw transaction
application. This does not claim a fresh validation of all old signatures.

Core tool commit `3f0cf82e` follows the current historical gate, retains raw
transaction order, logs every pre-activation list discrepancy, and still rejects
count mismatches everywhere and inclusion/order/duplicates at or after activation.
Boundary tests at 1,799,999/1,800,000 and framing tests passed. No daemon consensus
code, data or activation constants changed.

Full reconstruction restarted from genesis into new `raw-full-v2-*` artifacts in
tmux `francis:raw-full-rebuild-v2`. The failed first run remains preserved. Sorting
continues separately. This resolves this specific tool stop; full reconstruction
and equality proof are still pending.

### Streaming logical-root primitive verified
Added `stream_logical_root.py` to the core preparation tools. It hashes the
DGSTATE1 header followed by the three canonical sections without loading the
whole dataset into memory. Tests read the existing core cryptotest golden byte
vectors and reproduce its expected root exactly with buffer sizes 1, 7, 94 and
8192 bytes. Header bounds and exclusion of transport metadata also pass.
Receipt: `stream-root-tests.log` (three tests passed).

This is a hashing primitive, not an acceptance validator: section counts/order,
anchor identity and independent equality still require their own proofs. No
actual floor logical root has been computed yet. Running reconstruction uses
unchanged parser files during this hashing-tool addition.

### Reward-size field correction verified
Do not use RPC `block_size` as the consensus reward-window size. Core computes
`coinbaseTransactionSize + cumulativeSize`, passes it to `pushBlock`, stores it
as CachedBlockInfo.blockSize, and reads that field in getLastBlocksSizes. RPC
reports the explorer block size instead. At H the cache/transaction sum is 315
bytes while the RPC size is 434 bytes.

Reconstructed all 100 reward sizes for heights 2,699,901–2,700,000 directly from
raw miner transaction lengths plus ordinary transaction lengths. Every value
matches its cached reward size. The window median is 349 bytes. Receipt:
`reward-size-window-verified.json`; executable proof:
`tools/snapshot/verify_reward_size_window.py`; exit 0.
Earlier RPC-derived size-window observations (including the reported 468-byte
median for a nearby window) are NOT consensus reward-size proofs and must not
populate the snapshot consensus section. This correction does not itself change
already checked emission amounts, but future reward checks must use the correct
window and effective full-reward-zone clamp.

### Cached difficulty-window proof
Read the actual cached timestamps and cumulative difficulties at H-60 through H
(61 blocks). All identities/timestamps match the saved linked header evidence;
every adjacent cumulative-work delta matches the corresponding header difficulty.
The reconstructed retarget gives H+1 difficulty 7,339,552, matching the chain.
Receipt: `difficulty-window-verified.json`, `difficulty-window-proof.exit` = 0.
Together with the raw-verified 100 reward sizes, the needed rolling-window input
values are now captured; final consensus-record assembly remains pending.

Specification freeze still needs an explicit definition of the consensus-record
`anchor_raw_block_hash` field (algorithm and exact preimage). The current document
only calls it hash32, which is insufficient to distinguish the chain block ID
from a hash of serialized block bytes. Do not silently populate this ambiguous
field from one of those values. Resolve/document the codec contract before final
root construction; no byte-format change is assumed by this observation.

### Portable preparation fixtures and evidence catalog
Created nine deterministic synthetic output-stream fixtures: valid, truncated,
trailing bytes, wrong magic, duplicate, missing index, reordered amounts,
nonzero first index and empty. All expected accept/reject outcomes were observed;
fixture bytes, SHA-256 and outcomes are in
`output-negative-fixtures-v1/fixtures.json`. These exercise stream structure,
not the unimplemented package importer or consensus/wallet behaviour.

`preparation-evidence-catalog-v1.json` records hashes/sizes of 19 bounded evidence
artifacts. It explicitly labels the handoff INCOMPLETE and lists pending full
reconstruction, output equality, canonical verification and final packaging.
It does not bless a root or substitute for the source lineage of each proof.
Reproduction tools are committed in core at `8b87b326`.

### Deterministic packaging preparation
Added a bounded-memory fixed-record chunker for outputs (94 bytes) and spent
key images (44 bytes). It creates a new staging directory only, checks exact
source byte/count agreement and record framing, preserves record boundaries,
and writes per-chunk counts/SHA-256 plus the concatenated logical SHA-256.
It does not claim canonical-order verification or final manifest acceptance.

Three tests passed: different chunk boundaries reconstruct identical logical
bytes/hashes; bad size/magic and destination overwrite reject; reassembled core
golden-vector sections retain the expected package-independent logical root.
Receipt: `chunk-tests.log`. No full-data chunking has started; avoid duplicating
large data while merge/reconstruction are still running and space is reserved.

### Reconstruction performance experiment (not deployed)
Both jobs are CPU-bound. Added an optional independent nettle-based C absorption
helper for legacy Keccak; it does not link core hashing code. Twelve vectors
matched the existing Python/nettle helper, including rate-boundary lengths and
the archived 101,985 transaction. On 50 hashes of 65,536-byte input, C absorption
was 37x faster (0.00685s vs 0.25381s). This measures hashing only, not full decode
or reconstruction throughput. Receipt: `fast-raw-hash-benchmark-v2.json`.
The running reconstruction is unchanged. Before adoption, require byte-identical
end-to-end bounded reconstruction and a safe continuation/restart plan; no
mid-run helper replacement or unrecorded source change is permitted.

### End-to-end acceleration result: do not restart for this alone
The explicit optional native-hash entry point reconstructed blocks 0–10,000
and produced a byte-identical 26,637,814-byte stream (283,381 outputs) to the saved
baseline. `cmp` passed; receipt `native-first10001-job.log`, exit 0.
Whole-pipeline time was 22.11 seconds versus the earlier 24.48-second baseline.
These are non-isolated runs, so the modest difference is not a controlled speedup
claim. The 37x hash microbenchmark does not translate into a similar end-to-end
improvement; archive decoding and other work dominate this sample.

Decision: leave the already-progressing full reconstruction unchanged rather
than lose progress for this small measured gain. Optional entry point is saved
for future controlled runs; it does not alter baseline modules on disk.
Preparation suite now includes chunking tests: 2 key tests plus 27 suite tests
passed (`preparation-suite-v2.log`, exit 0). Actual private output equality and
final package approval remain unfinished.

### Manifest encoder ready; actual manifest still withheld
Added a bounded DGSNAPM1 encoder. Its complete encoded manifest matches the
existing core cryptotest golden bytes exactly. Tests reject unsupported versions,
duplicate/reordered chunk descriptors and unsafe paths. Builder also checks
format limits and refuses duplicate destination paths. Receipt:
`manifest-encoder-tests.log` (two tests passed).
No real package manifest or approved root was emitted: actual complete output
comparison, chunk receipts and final review remain required. Encoding tools do
not themselves grant data acceptance. Active merge/reconstruction are unchanged.

### Private reproducible source handoff artifact
Saved `preparation-source-d5067acbd2fd.tar` containing versioned preparation
tools, snapshot codec source and core golden-vector test source. Size 174,080
bytes; SHA-256 `1a1625d8a96a1531dda3b08d8ac70a4e8e8a781fa46e78a618eacb5b5daeca7c`.
A second git-archive generation produced the identical hash. The adjacent JSON
receipt records exact commit and dependencies; this is not a standalone full
core build or completed data package. It remains private on Kobe.

Preparation suite v3 passed: two key tests plus 29 suite tests. Exporter success
return is now explicit, removing the fixture-include compiler warning; exporter
and synthetic DB fixture both passed -Wall/-Wextra/-Werror syntax checking.
The completed export and active jobs retain their original source/binary
receipts, not this newer revision. No running reconstruction parser changed.

### Envelope acceleration adopted with preserved baseline
Profiling blocks 0–1,000 showed archive-envelope decoding consumed 12.5 of 14.2
profiled seconds. A specialized uint8-varint decoder avoids per-byte Reader calls
while retaining canonical/overflow/truncation checks. Its 0–10,000 reconstruction
was byte-identical to the baseline and took 9.935 seconds (earlier baseline 24.48s;
non-isolated timing). It also decoded 24 selected historical envelopes exactly
like the baseline, covering all block versions, upgrade boundaries and both
observed legacy inclusion cases. Proof: `fast-envelope-historical-proof.json`.

Adopted the explicit fast-envelope entry point without editing baseline modules.
The old v2 process was intentionally terminated by exact verified PID/cmdline;
its partial output and receipts remain intact (exit 143 is intentional, not a
new data fault). Receipt: `raw-v2-retirement.json`. Full v3 reconstruction starts
again at genesis in tmux `francis:raw-full-rebuild-v3`, writing new private
`raw-full-v3-*` files and recording all backend/source hashes. No archive data,
consensus rules, running node or notification settings changed.

The canonical merge completed all 678,335,340 records (63,763,521,960 bytes).
The wrapper is now checking full-stream structure and computing its checksum;
no final sort-wrapper completion receipt has been observed yet.

### Disk-safe complete comparison path
Added `compare_reconstruction_sorted.py`: create sorted reconstruction runs,
then compare each merged record directly against the canonical export. It avoids
writing another approximately 63.8 GB sorted copy and retains all source/runs.
This still performs complete byte equality, not sampling or aggregate-only hash
comparison. It rejects count mismatch, duplicates, malformed framing and differing
records, and produces the matched canonical SHA-256 on success.

Two unit tests passed. The real 73,492-record genesis sample compared successfully
with canonical hash `d1e58aed5d1cf6f8914cd6bfcd05f598906c27cfc0ec6b9e13f13505e15797a5`;
receipt `direct-compare-first1001.json`. Full comparison has NOT started: wait for
both completed reconstruction and canonical structural verification receipts.
Recheck disk space before creating runs. No cleanup or deletion was performed.

### Comparison wrapper integration tests
Ran the complete gated comparison wrapper against a separately labelled bounded
73,492-record fixture. It produced the correct final count/hash receipt. Then
repeated with an intentionally incorrect expected canonical hash: record equality
still passed, but the wrapper rejected the identity check and created NO final
acceptance receipt. The intermediate `.comparison` is intentionally retained and
must never be treated as final acceptance.

Receipts: `comparison-wrapper-fixture.log/.exit` (0),
`comparison-badidentity.log/.exit` (1, expected). Test directories are named
`comparison-wrapper-fixture-v1` and `comparison-wrapper-badidentity-v1`, with
SCOPE.txt explicitly saying bounded fixture only. Their synthetic completion
markers are not the real full-data job markers. This closes the wrapper’s
positive and final-identity negative tests; full-data comparison is still pending.

### Spent-key representative fixture
Saved the first 16 canonical records from the already-compared compressed
spent-key section as `spent-key-first16.fixture.bin` with its scoped JSON receipt.
Checked exact DGKI0001 round-trip, increasing key order and spend heights at or
below H. SHA-256: `976506b81fb06cba7ca97dd128dce79cdf97d0ff8c5527d0cd3513b4f0efddb2`.
The bounded decompressor was intentionally stopped after the prefix; this was not
a new whole-file zstd integrity test or another full spent-key audit.
Two codec tests pass against the core golden vector and malformed/boundary cases.
The previous full-stream spent-key evidence remains authoritative and unchanged.


### Canonical output section structurally verified
Full sort wrapper exited 0. All 678,335,340 records (63,763,521,960 bytes)
passed framing, numeric order, uniqueness and gap-free per-amount indexes.
Canonical section SHA-256:
`807eb27e38d38e3084004efb8eb7fe1e246be38e61e310061fab2bf7dd139376`.
Receipt: `floor-output-sorted-structure.json`. Its raw_chain_equivalence remains
NOT_CHECKED until independent reconstruction and complete comparison finish.

Saved 19 deterministic rank-spaced output fixtures including first/last and
midpoint, with byte offsets and per-record hashes. All round-trip through the
core C++ codec, and each complete value matches its archive output-cache row.
Files: `canonical-output-position-fixtures.bin/.json`,
`canonical-position-codec.log`, `canonical-position-cache.log`. This is developer
fixture coverage, not a random sample or a substitute for complete equality.

### Consolidated preparation regression and active-source audit
Regression v4 passed: 2 key tests plus 37 Python suite tests, the separate cutoff
builder integration checks, and byte/hash verification of all three frozen
format documents. ResourceWarning is treated as an error. Receipts:
`preparation-regression-v4.log/.exit` (0).
Compression round-trip tests now cover repeatable zstd output, exact logical
bytes, altered-input rejection and refusal to overwrite destinations. These are
bounded synthetic tests; no full package compression has been run.

The complete `raw-full-v3-tools.sha256` check passed while reconstruction was
running: binary and all baseline/optional parser sources remain exactly the
recorded versions. This validates reproducibility provenance, not full dataset
equality. The existing source bundle remains its specifically named older
revision; refresh the bundle at final handoff rather than relabeling it.

### Accelerated reconstruction caught up to preserved baseline
Compared every complete record retained from the intentionally stopped v2 run
against the corresponding v3 prefix: 10,015,130 records / 941,422,220 bytes,
all byte-identical. No incomplete trailing bytes were present in the preserved
baseline. Prefix SHA-256:
`31410dec8a67668f4536f2c4a298acea7c001a0fe85f74ba39e28cc118b20ae3`.
Receipt: `baseline-vs-fast-complete-prefix.json`. This extends backend-equivalence
proof beyond the small trial, including encountered historical inclusion cases.
It is still not the independent raw-versus-output-index full-section comparison.
V3 continues beyond that prefix; no baseline or temporary files were deleted.

### Manifest reader preparation
Added a bounded private v1 manifest reader: 1 MiB file limit, bounded strings and
chunk count, exact framing, safe ordered descriptors and canonical re-encoding.
Three tests pass: existing core golden manifest round-trip; rejection at every
truncation point; rejection of bad magic/version, trailing bytes and oversized
input. Receipt: `manifest-parser-tests.log`.
The reader parses claims only. It does not trust a supplied root or approve
chunk contents; final package verification still must bind expected identity,
verify compressed/logical chunks and recompute the complete logical root.
No active reconstruction modules or frozen format documents were changed.

### Read-only compressed chunk verification
Added a verifier for immutable private package directories. It checks compressed
size/hash before decompression, bounds decompressed bytes against the descriptor,
and verifies exact logical size/hash. It rejects traversal, symlink components,
wrong sizes/hashes and output exceeding the declared bound. Operational chunk
limit defaults to 128 MiB, fitting the current one-million-record staging plan;
this is a verifier policy parameter, not a change to frozen record encoding.

Integration test passed for a valid zstd chunk and injected failure cases with
ResourceWarning treated as an error. Receipt:
`compressed-chunk-verifier-tests.log`. This is chunk integrity only; expected
network/anchor/root and full section counts/order still belong to the eventual
whole-package acceptance check. No real package or root was approved.

### Unified preparation runner coverage
The documented preparation runner now includes all 41 Python unit tests, including
manifest parsing, compressed-chunk checks, fast envelopes and comparison helpers.
ResourceWarning is treated as an error. The runner passed; receipt:
`preparation-runner-v7.log/.exit` (0). Standalone cutoff-index integration remains
a separate binary-dependent command, with its earlier successful proof unchanged.
An initial broad discovery invocation incorrectly imported that standalone script;
its failed v5 receipt is retained, and corrected unit-only v6 passed all 41 tests.
The reproduction guide now correctly distinguishes running raw reconstruction
from the not-yet-started full comparison. No active parser source was edited.

### Capacity preflight before full comparison
Saved `comparison-capacity-preflight-v1.json`: observed free space minus remaining
raw reconstruction growth and one complete comparison-run set projects
59,572,719,194 bytes remaining. Comparison fits with the 16 GiB reserve;
a further full uncompressed output staging copy does NOT. Expected 679 run
files fit the observed 1024 descriptor soft limit. Recheck before execution.
Final assembly must use another approved storage location or a bounded
stream-to-compressed-chunks workflow rather than assume whole-section staging
fits. No source or temporary files were deleted; no cleanup is authorized.

### Bounded direct fixed-section compression
Added `compress_fixed_stream.py` to avoid a complete uncompressed staging copy.
It reads at most one million fixed records per chunk, validates framing and
expected whole-source count/hash, writes new zstd files, and independently
verifies each compressed/logical chunk. Partial files remain on failure, but
no section receipt is emitted on source-identity failure. It does not establish
canonical ordering, raw-chain equality, manifest identity or a logical root.
Output and key-image synthetic tests cover reproducibility, chunk boundaries,
round-trip verification, framing/hash errors, bounds and overwrite rejection.
Unified runner now passes 43 tests: `preparation-runner-v8.log/.exit` (0).
No actual full section was compressed. Compressed output still consumes disk;
recheck capacity before final assembly. Active reconstruction files unchanged.

### Manifest descriptor acceptance preflight
Added `check_manifest_layout.py`: requires caller-supplied network/genesis/anchor
identity, contiguous per-section descriptor indexes, positive sizes, complete
fixed records and counts matching manifest output/key-image totals. The private
policy requires one consensus record in one chunk. This helper must follow
strict manifest parsing; it does not itself verify paths, compressed contents,
record ordering, consensus decoding or the logical root. Synthetic positive
and negative cases pass. The integrated runner passes 44 tests with
ResourceWarning errors enabled: `preparation-runner-v9.log/.exit` (0).
Whole-package acceptance is still pending; no dataset root approved.

### Consensus record framing verification
Added strict bounded DGCW0001 decoder with exact anchor-height binding and
canonical re-encoding. Tests reject every truncation point, wrong magic/anchor,
oversized window counts and trailing bytes. The existing 1,826-byte candidate
decodes to 61 timestamps, 61 cumulative-work values and 100 reward sizes.
This proves framing only; prior window chain proofs remain separately required.
Unified runner passes 45 tests: `preparation-runner-v10.log/.exit` (0).
No active raw-reconstruction module or frozen document changed.

### Integrated private-package verifier prototype
Added `verify_private_package.py`, composing strict manifest parsing, caller-bound
network/genesis/anchor identity and expected root, contiguous descriptor layout,
compressed/logical chunk checks, output ordering and gap-free indexes across
chunks, sorted unique spent keys with cutoff-height checks, consensus framing
and expected consensus-byte identity, exact counts and recomputed logical root.
Use only immutable private directories. Chunk decoding is bounded by the
128 MiB verifier policy. It is not a daemon importer or chain provenance proof.
Synthetic end-to-end tests accept a valid package and reject wrong identity,
root or consensus hash, corrupt chunks, self-consistent duplicate output records
(including duplicates across chunk boundaries), and a forged claimed root even
when the caller supplies that claim as expected. All 48 preparation tests pass:
`preparation-runner-v11.log/.exit` (0). Real dataset verification has not run;
independent raw equality and trusted final root approval remain separate gates.

### Expanded complete-package synthetic coverage
Valid output index progression across chunk boundaries is accepted; duplicate
indexes across the same boundary are rejected. Self-consistent package fixtures
also reject duplicate/reordered spent keys and spend heights above the floor;
a spend exactly at the floor is accepted. All 50 preparation tests pass:
`preparation-runner-v13.log/.exit` (0). Existing core codec golden output has
global index 7, so it is not a valid complete-section fixture; golden codec/root
checks remain separate from these synthetic complete-package checks.

### Materialized synthetic package fixtures
Saved `package-acceptance-fixtures-v1/` in the private evidence directory.
It contains a valid three-section package and a deliberately invalid package
with duplicate output indexes but self-consistent chunk hashes and root.
Each includes explicit test-only expected inputs; `SCOPE.txt` states these are
synthetic development fixtures, not real chain data or an approved floor root.
`receipt.json` records all fixture file hashes and observed acceptance/rejection.
The valid fixture passed; the invalid fixture failed `output order/index`.
These small transport-level fixtures can accompany final developer handoff;
never use their test identities/roots as production trust inputs.

### CLI regression integrated
The package-verifier command now participates in the unified regression suite.
It emits valid success JSON for the synthetic package and rejects malformed,
missing-field and oversized trust-input files with nonzero exit and no success
stdout. All 51 tests passed: `preparation-runner-v14.log/.exit` (0). Earlier
provenance receipts remain tied to their named revisions, not relabeled.

### Compact floor node live validation
The local-only daemon implementation now uses flat immutable verification state
instead of expanding historical outputs and key images into legacy RocksDB rows.
It synchronized from block 2,700,000 through live height 2,999,334 with normal
transaction/ring-signature checks enabled, then restarted cleanly and resumed.
At block index 2,999,333 its hash matched both signaling and dego.bot.tips:
`6092337fb98fa494625ff01cd9dad23d822dc2ef6b5fd49d4bf3036517788395`.

Observed node footprint after catch-up was 46,000,806,016 bytes: 43,930,931,596
bytes of immutable floor state and 2,069,870,222 bytes of post-floor RocksDB.
A newly created wallet synchronized to 100%, and mining RPC produced a valid
426-byte template for height 2,999,335. The mining gate remains fail-closed unless
the complete compact floor state has loaded. The preparation suite passed all 53
tests; importer, database-record, atomic-activation and bounded-chunk native tests
also passed. A live DB cache fixture cannot run while the daemon owns the RocksDB
lock and was therefore not rerun during this soak.

This is strong feasibility and interoperability evidence, not final acceptance.
Real candidate submission/mining, controlled reorg and competing-fork parity
remain open. The daemon source is intentionally local on Kobe for later integration
into `development`, never `master`. Public receipt:
`docs/compact-node-validation-2026-11-28.json`.

### Rewind and canonical rejoin validation
A consistent compact-node clone was rewound from top index 2,999,338 to
2,999,299 and reconnected to the archive relay. The first returned canonical
block triggered a chain switch at 2,999,300 on greater cumulative work, then the
clone validated the remaining blocks and synchronized to 2,999,338. An initial
implementation queried the absent main-chain block at the fork height and threw
`unordered_map::at`; the fork-choice path now uses the null hash only while the
rewound main branch ends before that height. The rebuilt daemon passed the full
rewind/rejoin test and the primary compact node was restored synchronized. A
genuinely competing fork remains separate acceptance work.


### Isolated candidate and genuinely competing fork validation
The compact clone mined and accepted a real isolated block at height 2,999,300,
`49f12f1032951f0a52067de9f62dcf85f6dd8cb426ce689c0d62150c67aaca5e`.
After reconnecting to the private archive relay, the canonical block at the same
height, `c99a90f94f095da89fec6aaf9ec6aaf383474f0dac1723254e6abe5f01775fe8`,
was first retained as an alternative because both one-block branches had equal
cumulative work. Receipt of the next canonical block made that branch heavier;
the node switched to it, retained the isolated candidate as one alternative,
and synchronized to height 2,999,380. The selected height-2,999,300 header and
top block matched the primary compact node exactly.

The test exposed a separate compact-gap handshake defect: P2P chain negotiation
called `getBlockHashByIndex(0)` even though compact databases intentionally omit
rows below the floor. The final local daemon now supplies the canonical Currency
genesis hash for index zero. The final rebuilt binary is
`f96c4bcdd92f5c7913c07e6cc78fc63ff3a1af8454b42bf85928706baf7a2494`.
The 53-test Python preparation suite and all six native component/cache tests
passed; both compact nodes restarted on that binary and reported synchronized.
This closes the private Kobe acceptance scope. Source integration or production
deployment remains separately gated and was not performed.
