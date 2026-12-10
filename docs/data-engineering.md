# Data engineering for quantitative research

EbisRu exists to investigate predictive information and systematic decisions. I built its data infrastructure because some of those questions need more than a collection of price bars. It needs a reproducible account of what was observed, when it was available, which instrument/session it belongs to, and whether the underlying payload was complete. An error at this layer can become an apparently convincing model result later.

The largest completed recovery/conversion run processed **464,013,890 reported market-event records** from 108 compressed payloads. Its significance is the combination of scale and control: bounded processing, actual integrity checks, and accepted partitions that can survive interruption. The detailed [benchmark ledger](benchmarks.md) retains the exact run measurements.

<a id="data-engineering"></a>

## Ingestion and recovery

Historical REST adapters normalize provider responses behind a common market-data contract. I kept provider-specific retrieval separate from canonical records so downstream construction could depend on a stable schema rather than a transport format. The archive recovery uses authenticated S3-compatible DigitalOcean Spaces access, frozen object identities and a persistent retrieval ledger. Expected byte counts, received bytes and actual SHA-256 digests are checked before accepting a payload; full gzip decoding adds a separate integrity check. Remote metadata alone is not treated as payload verification.

A market-data WebSocket adapter also exists in the isolated shadow runtime. Its decoder, recorded replay and failure cases have local evidence. Authenticated streaming was not activated or certified.

## Bounded processing and storage

The memory constraint changed how I organized the work. Instead of retaining the whole tape, processing advances through bounded records/batches and serial sessions. Intermediate staging has a lifecycle: it is useful while constructing and validating a partition, then can be retired after completion without discarding provenance. This ties working memory and temporary storage to active work.


- Gzip JSONL is parsed into typed canonical records with bounded record and batch sizes.
- Chunked event construction derives one-second observations without retaining the entire tape in memory.
- Minute, second and subsecond research paths retain their distinct observation semantics; a completed bar is not a continuous event path.
- Compressed Parquet partitions provide column selection and batched reading. Training sequences are assembled on demand from shared session data.
- Session staging is retired only after verified completion; provenance and compact validated outputs remain.

The recovery's observed process-tree RSS peak was 871,366,656 bytes. This measurement applies to that recovery run, not every historical model or pipeline stage.

## Causal alignment and quality

Two records close in clock time are not necessarily interchangeable. Research needs event order, information availability, and a declared decision point. Instrument/session identity also prevents a temporal join from treating an overnight gap as ordinary continuity.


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

*A completion record is an acceptance boundary. Interrupted work returns to staging; completed work is skipped only after identity and integrity checks.*

Staged files and journals are flushed before atomic completion. Validation reports document real interruptions, resumed construction, unchanged repeat-completion hashes and skip behavior after staging retirement. Failure injection checks dependent-job blocking.

Earlier pipeline milestones recorded a generated-bytecode preservation exception and a separate memory breach. Those were retained in the research record; the measured recovery run has its own passing resource and preservation evidence. This portfolio does not generalize one successful run into a claim that every milestone was defect-free.

See [benchmarks](benchmarks.md) and evidence E1–E3, E6, E9.

## What the results mean beyond market data

The recovery completed in approximately 158 minutes with 0.871 GB observed peak process-tree RSS. That is one measured run, not a general throughput promise. It demonstrates that a large historical input need not become a large resident dataset when work is partitioned and batches are bounded.

The restart evidence is equally useful. Repeating a completed request left completion hashes unchanged; after staging retirement, valid completion could be recognized without downloading or overwriting the source again. These are the properties I want in enterprise backfills and reconciliations: retries converge on an accepted result instead of creating a second uncertain version.

The same design applies to event ingestion, object-store recovery, research data platforms, and batch pipelines whose downstream consumers need an explainable acceptance rule. Identity, provenance, and completion are data-model concerns, not just scheduler settings.

## Separate minute corpus and engineering scope

A fresh metadata-only audit verified **1,643,940 retained minute observations across 4,230 instrument-session Parquet partitions and 2,115 dates**. This is separate from the event recovery above. The [benchmark page](benchmarks.md) gives the denominator and explains why those rows, partitions and event counts must not be conflated.

The implementation demonstrates bounded Python/Arrow/Parquet processing, schema/support validation, provenance, session boundaries and recovery. It is not presented as a Spark cluster or distributed processing benchmark. S3-compatible object access does not imply AWS deployment. The streaming adapter's local replay evidence does not establish an activated live feed.

For the infrastructure consuming these datasets, see [trading and execution boundaries](trading-infrastructure.md). For the professional review path, see the [data-engineering portfolio overview](https://github.com/abhichkrbrty/abhichkrbrty/blob/main/docs/data-engineering.md).

[Return to the research program](../README.md) · [Industry and academic context](research-context.md).
