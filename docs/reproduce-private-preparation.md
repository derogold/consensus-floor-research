# Reproduce the private preparation

Status: commands for the current tools; raw reconstruction is running. The
full-data comparison has not started.
Do not interpret this runbook as a successful final package receipt. Work on an
approved development host, not the runtime host. Use the preserved read-only
checkpoint and private storage; never run against a mutable live database.

## Source and build

Tools live in the core development checkout under `tools/snapshot/`. Record its
exact commit and clean/dirty state. Preserve the matching RocksDB headers/library
revision: system RocksDB was previously unable to read this archive format.

```
bash tools/snapshot/build_preparation_tools.sh ROCKSDB_SOURCE LIBROCKSDB_A NEW_BIN_DIR
bash tools/snapshot/run_preparation_tests.sh
python3 tools/snapshot/test_cutoff_index.py NEW_BIN_DIR/build_cutoff_index
```

The build script refuses an existing destination and saves source, dependency
library and binary hashes. Optional native hash absorption requires nettle
headers/library; the baseline uses `libnettle.so.8` through Python ctypes.

## Source transaction-height lookup

The existing evidence directory contains the separately retained extractor
`export-tx-heights.cpp` and its 36-byte-row output
`tx-heights-h2700000-v2.bin`. This extractor hardcodes the preserved checkpoint
relative path; review that path before reproducing it. Retain its own source
hash, command, exit and counts. Do not silently replace this source with a
later live database or claim an independently sourced chain.

```
NEW_BIN_DIR/build_cutoff_index TX_HEIGHT_ROWS NEW_SORTED_HASH_INDEX
NEW_BIN_DIR/export_floor_outputs CHECKPOINT_DB NEW_SORTED_HASH_INDEX NEW_UNSORTED_OUTPUTS 0
```

Use shell `set -euo pipefail`, unique destinations, private umask and tmux.
Require successful exit and `PASS scope=full`, then calculate SHA-256. A row
limit other than zero is only a bounded test. Outputs include spent decoys.

## Canonical export and independent reconstruction

```
python3 tools/snapshot/sort_output_records.py VERIFIED_UNSORTED NEW_SORTED NEW_RUN_DIRECTORY
python3 tools/snapshot/verify_output_stream.py NEW_SORTED > NEW_STRUCTURE_RECEIPT
set -o pipefail
NEW_BIN_DIR/stream_raw_blocks CHECKPOINT_DB 0 2700000 |
  python3 tools/snapshot/reconstruct_raw_outputs.py 2700000 NEW_RAW_RECONSTRUCTION
```

Capture stderr and pipeline exit separately. Reconstruction starts at genesis
because per-amount global indexes depend on all earlier outputs. Existing
historical inclusion rules apply: discrepancies before activation are logged;
after height 1,800,000 identity/order/uniqueness are enforced. No validation rule
is changed by decoding. This is not signature/PoW replay.

After reconstruction succeeds, sort it separately with the same numeric order,
verify structure and use `cmp` on the complete canonical files. Save both byte
counts/hashes and cmp exit. Any mismatch requires investigation, not a patch to
force equality. The two full files have NOT yet been compared successfully.

## Space and recovery

Each output copy is approximately 63.8 GB. A sort needs its source, temporary
runs and destination simultaneously. Recheck free space before starting each
stage, reserving room for other active jobs. No automated temporary deletion is
provided. Preserve the checkpoint, original inputs and proof receipts.

Every stage uses a new destination. Partial outputs after failure are not
accepted, renamed to complete, appended to or overwritten. Restart a corrected
stage with new names and a recorded source revision. Do not edit parser modules
under an active reconstruction.

## Final assembly gates

Use the previously compared spent-key stream and verified consensus-window
candidate, not RPC block-size fields. Freeze document checksums must still match.
Chunk staging, direct compressed assembly, streaming-root and complete-package
verification helpers have bounded tests. Actual full-data compression, manifest,
logical root and final complete-package verification remain pending.
No final root may be approved from a mere process exit or checksum alone.

## Current lower-space comparison entry point

Instead of materializing a second sorted reconstruction copy, use the tested
merge-to-reference comparator after v3 reconstruction and canonical verification
finish:

```
bash tools/snapshot/run_full_output_comparison.sh EVIDENCE_DIRECTORY NEW_RUN_DIRECTORY NEW_RECEIPT.json
```

This wrapper requires successful job exit receipts, equal source sizes, canonical
structure proof, recorded source hashes and scratch space plus 16 GiB reserve.
It retains the intermediate `.comparison` result separately. The final receipt
is created only after exact equality and matching the previously verified
canonical hash/counts. Do not accept the intermediate receipt alone. The wrapper
syntax and rejection of an unfinished input have been tested; the full dataset
run remains pending. It does not schedule itself or poll for completion.

## Bounded assembly and verification helpers

`compress_fixed_stream.compress(source, new_directory, section, expected_count,
expected_sha256)` writes fixed-record zstd chunks directly, avoiding a full
uncompressed staging copy. Section is `outputs` or `key-images`; input must
already be an immutable uncompressed verified stream. It checks framing and
source identity, not chain provenance or ordering. Do not start this concurrently
with reconstruction/comparison merely because a helper exists. Recheck space.

`verify_private_package.verify_package(directory, manifest_name, identity,
expected_root, expected_consensus_hash)` checks a completed immutable package.
Supply trusted expected network, genesis hash, anchor height/hash, logical root
and consensus-byte hash from separate evidence, never by trusting values read
from the supplied manifest. It verifies bytes, structure and identity; raw-chain
equality receipts and development/importer acceptance remain separate.

The current unified preparation runner covers 50 tests. Provenance receipt
`preparation-tool-provenance-v2.json` records exact core/research revisions,
59 tool hashes, Python/zstd versions and the v13 test-log hash. It is a dated
tool checkpoint, not the final handoff source bundle.

### Package verifier command

```
python3 tools/snapshot/verify_private_package.py IMMUTABLE_PACKAGE manifest.bin TRUSTED_INPUTS.json
```

The separately reviewed JSON must contain `identity` (at least `network`,
`genesis_hash`, `anchor_height`, `anchor_hash`), `expected_root`, and
`expected_consensus_hash`. Never generate production trust inputs by copying the
untrusted manifest. Success emits JSON to stdout; a failed check exits nonzero.
The CLI reads at most 64 KiB of trust input and 1 MiB of manifest data.

For development only, `package-acceptance-fixtures-v1/valid` contains a synthetic
package and `expected-test-inputs.json`. Its sibling `duplicate-output` must
fail. Their test roots are not production trust anchors. CLI receipts:
`package-verifier-cli-fixture-v1.json` and
`package-verifier-cli-negative-v1.stdout/.stderr` (empty stdout on rejection).


## Deterministic whole-package assembly

`tools/snapshot/assemble_private_package.py` takes a private JSON configuration containing trusted source paths, exact SHA-256 identities, record counts, and the frozen manifest metadata. It refuses a non-empty destination, compresses fixed-record sections in deterministic single-threaded zstd chunks, encodes the manifest, computes the logical root, and runs the independent full-package verifier before writing an acceptance receipt. Source files are read-only and blockchain data is never stored in this repository.

The synthetic round-trip regression is part of `run_preparation_tests.sh`. A real package is accepted only when `assembly-receipt.json` reports both deterministic assembly and full verifier PASS against separately trusted inputs.
