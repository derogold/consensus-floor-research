# Private handoff format freeze — revision 1

Scope: the v1 byte format and development contract, not approval of any dataset,
logical root, importer, mining deployment or public release.

The versioned receipt `private-handoff-format-freeze-v1.json` binds the exact
snapshot specification, acceptance scope and implementation test skeletons by
SHA-256. Historical progress notes remain mutable and are deliberately excluded.
Any later change to bound documents requires an explicit new freeze revision;
do not overwrite this receipt to disguise a contract change.

The current root and candidate records have been tested against the existing
core golden vectors and C++ codec. Those checks establish encoding compatibility,
not a completed full-data comparison. The C++ reference codec round-tripped
73,492 reconstructed sample outputs and the 1,826-byte consensus candidate.

Mainnet anchor: immediately after 2,700,000; first validated block 2,700,001.
The consensus raw-block digest is SHA-256 of exact decoded `RawBlock.block`
bytes, separate from the chain block ID. Window ranges and reward-size meaning
are specified in the bound snapshot document.

Outstanding data acceptance remains explicit: full independent reconstruction,
complete output equality, sorted structural verification, immutable packaging,
manifest/root receipt and final handoff review. Preparation code is on Kobe in
the core development checkout; datasets and transaction-bearing fixtures remain
private. This receipt does not publish that implementation code or dataset.
