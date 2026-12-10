<div align="center">

# EbisRu

### Market data systems · Quantitative research · Machine learning

**Independent personal research by [Abhi Chakraborty](https://github.com/abhichkrbrty)**

From compressed event archives to causal datasets, validated models and restartable research infrastructure.

[Architecture](docs/architecture.md) · [Engineering benchmarks](docs/benchmarks.md) · [Machine learning](docs/machine-learning.md) · [Synthetic demos](demo/README.md)

</div>

---

## Engineering at a glance

| 464 million | 108 payloads | 60 sessions | 0.871 GB |
|:---:|:---:|:---:|:---:|
| Recovered trade + quote records | SHA-256 verified | Integrated detailed corpus | Observed peak process-tree RSS |

The archive recovery processed **11.64 GB in approximately 158 minutes**, recovering 54 sessions and integrating six existing sessions. These are measurements from one completed private research run; [scope, exact counts and limitations](docs/benchmarks.md) are documented.

A separate metadata audit verified **1,643,940 minute observations across 4,230 instrument-session partitions and 2,115 dates**. This retained minute corpus is separate from the event-recovery measurement above. [Measurement boundaries](docs/benchmarks.md#separate-retained-minute-corpus).

**Choose a review path:** [Data engineering](docs/data-engineering.md) · [Quantitative research](docs/quantitative-research.md) · [Trishul research case study](docs/case-studies/trishul.md) · [Trading infrastructure](docs/trading-infrastructure.md).

## What I built

- **Data engineering:** provider adapters, integrity-checked archive recovery, compressed columnar storage, bounded event processing and atomic session commits.
- **Time-series systems:** causal joins, exchange-calendar partitions, multi-resolution state and feature pipelines, explicit freshness and missingness.
- **Quantitative research:** preregistered comparisons, statistical state models, session-level uncertainty, baseline controls and documented negative findings.
- **Machine learning:** completed causal temporal-network training, training-only transforms, masked multi-task losses and independently validated inference.
- **Options intelligence:** separate causal state and outcome contracts, fixed statistical models and quote-side economic diagnostics.
- **Reliability:** interruption/restart checks, deterministic replay, future-suffix mutation tests and a locally validated virtual execution boundary.

## System design

```mermaid
flowchart TB
    A[Historical REST and private archives] --> B[Verified session partitions]
    B --> C[Causal feature data]
    B --> L[Separate future outcomes]
    C --> R[Model research and evaluation]
    L --> R
    C --> I[Feature-only inference]
    R -. private model artifacts .-> I
```

## Implementation status

| Area | Verified status |
|:---|:---|
| Historical ingestion, archive recovery and dataset construction | Implemented; completed runs and validation recorded |
| Statistical and neural modeling | Trained and evaluated locally; findings mixed |
| Independent inference | Implemented; serialization and causal-input checks passed |
| WebSocket ingestion and virtual shadow runtime | Implemented; recorded replay tested; authenticated streaming inactive |
| Broker execution foundation | PAPER-only adapter and tests inspected; operational deployment not established |
| Live trading and profitable strategy | No production deployment or profitability claim |

**Implemented** means source was inspected; **tested** means a saved validation report or test source supports the stated scope. **Deployed** requires operational evidence, which this review does not establish. Planned work remains labeled separately. [Evidence map](docs/evidence.md).

## Explore the work

| Case study | Focus |
|:---|:---|
| [Architecture](docs/architecture.md) | Contracts, information flow and operational boundaries |
| [Data engineering](docs/data-engineering.md) | Recovery, reconciliation, storage and restart safety |
| [Quantitative research](docs/quantitative-research.md) | Causal mathematics, statistical models and validation design |
| [Machine learning](docs/machine-learning.md) | Temporal architecture, training and inference |
| [Trishul](docs/case-studies/trishul.md) | Recurrent state, memory interventions, probabilistic scenarios and negative findings |
| [Trading infrastructure](docs/trading-infrastructure.md) | Provider/risk/order contracts, PAPER adapter and virtual shadow boundaries |
| [Options intelligence](docs/options-intelligence.md) | Contract state, modeling and data limitations |
| [Benchmarks](docs/benchmarks.md) | Exact engineering measurements and scope |
| [Research findings](docs/research-findings.md) | What held up, what failed and what remains unresolved |
| [Technology stack](docs/technology-stack.md) | Tools tied to inspected implementation |

## Run the public demonstration

```sh
python3 -B demo/synthetic_pipeline.py
python3 -B demo/probabilistic_evaluation.py
python3 -B -m unittest discover -s demo -p 'test_*.py' -v
```

The demo uses **entirely synthetic financial data**, Python's standard library and no network access. It illustrates normalization, causal alignment, session partitioning and quality checks. It is original educational code; it contains no proprietary strategy logic.

## About this portfolio

EbisRu is an **independent personal research project, separate from RuruSystems**. This repository presents selected engineering accomplishments and research methodology.

**The proprietary implementation and research datasets are private. Technical walkthroughs are available upon request**, subject to confidentiality and data-license restrictions. This public repository contains documentation and synthetic examples only; it includes no model weights, licensed observations or private research artifacts. See [public-content boundaries](NOTICE.md).

## Related engineering work

[Three-track professional portfolio](https://github.com/abhichkrbrty/abhichkrbrty) · [KalRu software/AI architecture](https://github.com/abhichkrbrty/Kala-Engine) · [Current evidence and extension audit](docs/publication-audit.md).
