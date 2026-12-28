# Recover a delimited source

Use this procedure when the encoding, dialect or record boundaries are uncertain.

1. Preserve the original bytes, size and checksum. Work on a copy. Check the producer's encoding and byte-order mark. Decode strictly. Record undecodable byte ranges rather than dropping bytes.
2. Confirm the delimiter, quoting, escape rules and header against samples from multiple regions. Treat inference as provisional. Map duplicate, blank and repeated headers explicitly.
3. Parse logical records with the agreed dialect. For example, with [Python's CSV reader](https://docs.python.org/3/library/csv.html), open the file with `newline=""` and use `strict=True`. A quoted record may span lines. Check field counts separately.
4. Quarantine a wrong-width record with its position and reason. If broken quoting leaves the next boundary uncertain, stop and isolate the unresolved span. Do not resume by splitting lines or claim a complete row count.
5. Apply the same schema across chunks. Keep identifiers such as `00102` as text. Resolve dates, decimal conventions and null tokens from the source contract. Record failed conversions.
6. Reconcile data records to accepted, quarantined and intentionally filtered counts before deduplication. Verify producer control totals when available. Flag unresolved bytes or boundaries before publication.

Return the parser settings, column mapping, reconciled counts and unresolved cases. Share only redacted examples.
