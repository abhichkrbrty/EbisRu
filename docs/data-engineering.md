# Data engineering

The strongest scale evidence is a completed recovery and conversion of **464,013,890 reported market-event records** from 108 compressed archive payloads. The implementation processes sessions serially and streams bounded batches, rather than loading the entire event corpus into memory.

## Ingestion and recovery

Historical REST adapters normalize provider responses behind a common market-data contract. The archive recovery uses authenticated S3-compatible DigitalOcean Spaces access, frozen object identities and a persistent retrieval ledger. Expected byte counts, received bytes and actual SHA-256 digests are checked before accepting a payload; full gzip decoding adds a separate integrity check. Remote metadata alone is not treated as payload verification.

A market-data WebSocket adapter also exists in the isolated shadow runtime. Its decoder, recorded replay and failure cases have local evidence. Authenticated streaming was not activated or certified.

## Bounded processing and storage

- Gzip JSONL is parsed into typed canonical records with bounded record and batch sizes.
- Chunked event construction derives one-second observations without retaining the entire tape in memory.
- Minute, second and subsecond research paths retain their distinct observation semantics; a completed bar is not a continuous event path.
- Compressed Parquet partitions provide column selection and batched reading. Training sequences are assembled on demand from shared session data.
- Session staging is retired only after verified completion; provenance and compact validated outputs remain.

The recovery's observed process-tree RSS peak was 871,366,656 bytes. This measurement applies to that recovery run, not every historical model or pipeline stage.

## Causal alignment and quality

A backward as-of join chooses the latest observation at or before a decision. Strict-prior-quote trade classification uses an earlier quote where required. Future observations never repair earlier state. An invalid newest quote invalidates current state; the reader must not search backward for an older valid quote and present it as current.

Qualification checks source ordering, expected record counts, timestamps, duplicate/conflicting identities, invalid or stale quotes, calendar grids and target-specific missingness. Provider conditions and corrections remain visible; the recovery does not claim a fully restated consolidated tape.

Independent checks reconstruct selected numerical fields and actual event windows. Future-suffix mutation verifies that later observations cannot change earlier feature identities. Recorded replay and incremental state are compared at declared tolerances.

## Atomic completion and restart safety

```mermaid
stateDiagram-v2
    [*] --> Staging
    Staging --> Validation
    Validation --> Committed: hashes and dependencies pass
    Staging --> Interrupted: interruption
    Validation --> Rejected: mismatch or corruption
    Interrupted --> Staging: isolated retry
    Committed --> VerifiedSkip: same request and valid completion
    Committed --> Rejected: changed request or corrupt files
```

Staged files and journals are flushed before atomic completion. Validation reports document real interruptions, resumed construction, unchanged repeat-completion hashes and skip behavior after staging retirement. Failure injection checks dependent-job blocking.

Earlier pipeline milestones recorded a generated-bytecode preservation exception and a separate memory breach. Those were retained in the research record; the measured recovery run has its own passing resource and preservation evidence. This portfolio does not generalize one successful run into a claim that every milestone was defect-free.

See [benchmarks](benchmarks.md) and evidence E1–E3, E6, E9.

## Separate minute corpus and engineering scope

A fresh metadata-only audit verified **1,643,940 retained minute observations across 4,230 instrument-session Parquet partitions and 2,115 dates**. This is separate from the event recovery above. The [benchmark page](benchmarks.md) gives the denominator and explains why those rows, partitions and event counts must not be conflated.

The implementation demonstrates bounded Python/Arrow/Parquet processing, schema/support validation, provenance, session boundaries and recovery. It is not presented as a Spark cluster or distributed processing benchmark. S3-compatible object access does not imply AWS deployment. The streaming adapter's local replay evidence does not establish an activated live feed.

For the infrastructure consuming these datasets, see [trading and execution boundaries](trading-infrastructure.md). For the professional review path, see the [data-engineering portfolio overview](https://github.com/abhichkrbrty/abhichkrbrty/blob/main/docs/data-engineering.md).
