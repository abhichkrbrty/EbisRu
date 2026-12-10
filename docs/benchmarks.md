# Engineering benchmarks

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/archive-recovery-dark.svg">
  <img alt="Verified archive recovery: retrieve, verify, convert atomically and integrate; resource measurements apply to this run only" src="../assets/archive-recovery-light.svg">
</picture>

## Archive recovery and conversion

The figures in this section describe one completed **private archive recovery and conversion run**. They were checked against its final resource receipt and per-session qualification table. They were not rerun to prepare this portfolio, and licensed data are not provided for public reproduction.

| Measurement | Verified value | Scope |
|:---|---:|:---|
| Recovered reported event records | **464,013,890** | 54 new sessions; trades plus quotes |
| Quote records | 417,645,731 | Source record counts in recovered sessions |
| Trade records | 46,368,159 | Source record counts in recovered sessions |
| Verified compressed payloads | **108** | Actual SHA-256, byte-count and full gzip checks |
| Archive bytes transferred | **11,641,136,204** | 11.641 GB decimal; approximately 10.842 GiB |
| New sessions / reused sessions | **54 / 6** | No reused raw session redownloaded |
| Integrated detailed sessions | **60** | Distinct dates, including early closes |
| Integrated one-second observations | **1,382,400** | 1,382,098 valid-current observations |
| End-to-end elapsed time | **157.674 minutes** | Approximately 158 minutes; full run wall time |
| Observed aggregate process-tree RSS peak | **871,366,656 bytes** | 0.871 GB decimal; approximately 0.812 GiB |
| Observed peak logical disk footprint | **3,568,049,194 bytes** | Staged/derived run footprint; not all external storage |
| Payload GET attempts / retries | **108 / 0** | Receipt-backed recovery scope |

## Interpretation

The event total is the sum of 54 session records: quote records plus trade records. It is not a count of independent research examples, unique market opportunities or a certification of every event emitted by an exchange. Original provider semantics and correction limitations remain.

The 60-session corpus includes six existing sessions; it does not mean 60 sessions were newly downloaded. The 11.64 GB transfer is compressed payload volume. Peak disk is lower because verified source staging was retired session by session.

Elapsed time includes retrieval, conversion, feature construction, validation and closeout. It is not pure parser latency or sustained streaming capacity. The run used serial heavy work with thread limits. The retained receipt does not provide a complete hardware specification, so this is a case-study measurement rather than a portable hardware comparison.

RSS was sampled across the owned process tree; it is an observed peak, not a guarantee about an unsampled instantaneous maximum. It excludes unrelated applications and the operating system. Other project stages have separate resource histories, including an earlier recorded memory breach.

## What the public demo measures

The tiny [synthetic pipeline](../demo/README.md) verifies behavior only. Its output is deliberately small and is not offered as a reproduction of the private scale benchmark.

Evidence: E2–E3 in the [evidence map](evidence.md). Decimal GB means 10^9 bytes; GiB means 2^30 bytes.

## Separate retained minute corpus

A read-only Parquet-footer audit on **9 December 2026** independently counted:

| Measurement | Verified value | Scope |
| --- | ---: | --- |
| Minute observations | **1,643,940** | Retained structural-state minute corpus, two instruments |
| Instrument-session partitions | **4,230** | Physical Parquet files; one instrument/date partition |
| Distinct session dates | **2,115** | Paired retained instrument dates |
| Per-instrument observations | **821,970 each** | Two declared instruments; no broader universe claim |

This measurement reads metadata rather than publishing market observations. It is a different dataset from the 60-session detailed one-second corpus and the application's recent-minute canonical snapshot. It has no attached 158-minute runtime or 0.871-GB memory claim. Physical partitions and repeated timestamps across instruments are not independent statistical trials. Row count alone does not certify completeness, point-in-time availability, data quality or prediction value.

Evidence E10 identifies the bounded metadata verification; raw paths, file contents and licensed observations remain private.
