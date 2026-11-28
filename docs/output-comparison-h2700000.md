# Height 2,700,000: output comparison

The unmodified index export failed strict comparison against raw reconstruction:
eight records differed, all in the transaction-hash field of one transaction.
Core reserialization and dego.bot.tips corroborated the reconstructed hash.
The historical cause of the index discrepancy remains unresolved.

We preserved the original and applied the eight reviewed changes to a separate
copy. After numeric sorting, all 678,335,340 records (63,763,521,960 bytes)
matched the reconstruction byte for byte. SHA-256:

- Original: 807eb27e38d38e3084004efb8eb7fe1e246be38e61e310061fab2bf7dd139376
- Corrected: 8263ab65ee4777a3a25b2a6d1d5cf9c7e838587c9b37596e77ad132d220947e9

To repeat with local data, review each discrepancy against raw reconstruction,
then run `python3 tools/snapshot/apply_output_correction.py SOURCE NEW_COPY MANIFEST`.
The JSON manifest has a patches array: zero-based record, byte offset, and
hexadecimal before/after records. Re-run the full comparator and checksum both
files. A successful patch application alone does not establish equivalence.
This result covers outputs only; it is not floor-import acceptance.
