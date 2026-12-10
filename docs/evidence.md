# Evidence and claim scope

This portfolio was prepared on **December 3, 2026** through a bounded read-only review of selected private source files, final reports, validation reports, resource receipts and a session qualification table. No private experiment, training job, market-data acquisition or broker connection was run for this review.

The identifiers below let a technical walkthrough trace claims to retained private evidence without publishing its contents or storage locations. The public documentation is a summary, not an independent public reproduction of the private research.

| ID | Private evidence reviewed | Public claim supported |
|:---|:---|:---|
| E1 | Provider-neutral ports; historical REST adapters; PAPER adapter and test source | Integration and execution abstractions exist; deployment not established |
| E2 | Archive-recovery final report, validation report and resource receipt | 108 verified payloads, 11.64 GB, elapsed time, observed RSS and restart checks |
| E3 | Per-session qualification CSV, transaction/reader code and bounded event parser | Exact recovered event counts, 60-session corpus, causal processing and atomic partitions |
| E4 | Movement neural report, validation report, reproduction notes, network and preprocessing source | Completed training; causal architecture and independent inference validation |
| E5 | Options foundation and statistical-model reports, validation reports | Independent option state/outcome design, completed statistical fitting and inference |
| E6 | Shadow implementation report and WebSocket adapter source | Recorded local replay, durable virtual state and inactive streaming boundary |
| E7 | Options quote/economics research report | Contract-selection, freshness and quote-side economic limitations |
| E8 | State discovery, transition and information-content reports; earlier neural reuse inventory | Statistical model breadth, methodological controls and negative findings |
| E9 | Structural-state report/validation and pipeline acceptance report | Multi-resolution state, deterministic replay, bounded storage and documented exceptions |

## Status vocabulary

- **Implemented:** an inspected source implementation exists, or the named report records implementation with explicit scope.
- **Tested:** saved validation evidence or inspected test source covers the stated behavior. Private tests were not rerun here.
- **Completed research run:** a saved final report and related receipts record execution.
- **Deployed:** operationally running with supporting evidence. No production deployment is claimed here.
- **Planned:** a proposed capability or qualification gate; not a completed accomplishment.

Numerical public measurements describe engineering counts and resource use. Provider observations, outcome distributions, model predictions, model coefficients, trading parameters and private artifact paths are excluded. The [benchmark page](benchmarks.md) explains the measurement denominator and limits.

## December 9 extension

The original E1–E9 assessment remains a December 3 snapshot. A separate read-only extension reviewed current source and retained research through **9 December 2026**.

| ID | Additional evidence reviewed | Public claim supported |
| --- | --- | --- |
| E10 | Retained minute structural-state Parquet footers, physical partition count and distinct parent-date count | 1,643,940 rows, 4,230 instrument-session partitions, 2,115 dates; metadata-only measurement separate from archive recovery |
| E11 | Current Trishul statistical/recurrent/native/access/economic/relational modules, relevant tests, final/validation reports, exposure manifests and source-rights decisions | Implemented research components, completed experiments and qualitative negative/inconclusive findings; blocked new fits not claimed executed |

No private source or market-derived result table was copied. Engineering counts are published with their scope; raw observations, fitted parameters, exact strategy rules and numeric forecast/economic outputs remain excluded. New public evaluation code is independently written and synthetic. [Extension audit](publication-audit.md).
