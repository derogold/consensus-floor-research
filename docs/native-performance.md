# Native reconstruction and comparison (2026-11-28)

This repository publishes specifications and source tools, not blockchain data,
private datasets, database checkpoints or a floor release. Historical progress
notes are dated evidence, not current approval. Native tools remain experimental;
full independent equality and final package acceptance are not yet complete.

## Observations

- Python reconstruction: 195,622,609 output records in approximately 4 hours
  43 minutes before an explicitly requested stop.
- Standalone C++ reconstruction: 499,922,399 outputs at height 2,300,000 in
  48m38s. This is 73.7% of the expected 678,335,340 outputs, not completion.
- Every byte of the saved Python prefix (18,388,525,246 bytes) matched the
  native prefix. The datasets themselves are not published here.
- Native Keccak microbenchmark: 1,000 calls on 4,096-byte buffers took
  0.3361s with Python byte feeding versus 0.00953s in C, about 35.3x.
  This is a hash-only microbenchmark, not end-to-end acceleration.
- Native comparator: 1M reversed records 0.335s versus Python 1.250s;
  300k shuffled records sampled from beginning/middle/end of the canonical
  export 0.096s versus Python 0.600s. Both matched exactly.
- Eight-million-record comparison, repeated single/eight/eight/single workers:
  2.869/1.900/1.780/2.799s. Production choice remains single-worker native.
  Sorting can be parallel; the global merge is serial. Cache effects, reverse
  input and small samples prevent treating these timings as a full-run ETA.

The important lesson is to benchmark the actual volume and hot loop. Python
orchestration is useful; per-byte and per-record interpreter work was expensive.
Block-height percentages are misleading on output-heavy spam ranges.

## Build on Linux (little endian)

Requires a C++17 compiler, pthreads, Nettle development library, and RocksDB
headers/library for the raw reader. Python reference hashing uses libnettle.so.8.

```sh
mkdir -p build
c++ -O3 -std=c++17 -Wall -Wextra -pthread tools/snapshot/reconstruct_native.cpp -lnettle -o build/reconstruct-native
c++ -O3 -std=c++17 -Wall -Wextra -pthread tools/snapshot/compare_native.cpp -o build/compare-native
c++ -O3 -std=c++17 tools/snapshot/stream_raw_blocks.cpp -lrocksdb -o build/stream-raw-blocks
bash tools/snapshot/run_preparation_tests.sh
```

Use your own compatible, immutable full-history RocksDB archive checkpoint.
No live writable database is required or recommended. The reader uses the
historical archive key/value encoding, not arbitrary Bitcoin or modern databases.

```sh
set -o pipefail
build/stream-raw-blocks "$ARCHIVE_DB" 0 2700000 | build/reconstruct-native 2700000 "$NEW_OUTPUT"
# Only after successful completion, compare against an independently exported,
# canonically sorted DGOUT001 output table from the same chain/cutoff:
build/compare-native "$NEW_OUTPUT" "$CANONICAL_OUTPUT" "$NEW_SCRATCH_DIRECTORY" 1
```

The floor endpoint is inclusive. Never overwrite existing output. The native
reconstructor assigns amount-specific indexes in chain order and checks the
historical transaction inclusion policy; it is NOT full consensus/signature
validation. It uses bounded background write buffers and fsync before PASS.
There is no resumable checkpoint implementation.

The comparator externally sorts one-million-record runs and performs exact
94-byte equality in numeric (amount,index) order, rejecting duplicate indexes.
Allow roughly one output-table-size of scratch plus a 32GiB reserve. Sources
must remain immutable. Scratch runs are retained; no automatic deletion.
Its JSON result does not yet contain a SHA256 provenance receipt: retain source
hashes, compiler/build versions and process exit statuses separately. Existing
Python orchestration wrappers still refer to the earlier Python reconstruction;
do not mistake them for integrated native production acceptance.

The supplied Python tests/reference parsers provide bounded checks. Initial native
reconstruction proof covered 10,001 real blocks plus the later full Python prefix.
Native comparator tests rejected duplicates, mismatches, truncated records and bad
magic. These observations do not establish final dataset correctness.
