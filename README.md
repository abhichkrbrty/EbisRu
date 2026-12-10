# EbisRu

**Market data systems · Quantitative research · Machine learning**
Independent research and engineering by [Abhi Chakraborty](https://github.com/abhichkrbrty).

I built EbisRu to investigate market behavior at a resolution that price candles cannot explain. A candle compresses a period into a few values; it loses the order of trades, changing quotes, liquidity, and the conditions under which a decision could have been made. Before I could ask a useful modeling question, I needed a historical record I could trust.

That requirement grew into a data and research system: recovering archives, validating what arrived, constructing causal observations, fitting models, comparing them against strong controls, and keeping research outputs separate from execution decisions.

**Explore:** [Data engineering](docs/data-engineering.md) · [Quantitative research](docs/quantitative-research.md) · [Trishul world-model research](docs/case-studies/trishul.md) · [Run the synthetic examples](demo/README.md).

<a id="about-this-portfolio"></a>
<a id="market-data-systems--quantitative-research--machine-learning"></a>

## Building the data foundation

The difficult part of a large historical backfill is knowing when it is correct. A downloaded object can be incomplete. A restarted job can duplicate work. A temporal join can silently use a future observation. A model can appear to improve because its comparison population changed.

I addressed these as connected problems. The recovery path freezes object identities, verifies actual bytes and SHA-256 digests, fully reads compressed payloads, and records completion. Processing proceeds through bounded batches and session partitions. Staged outputs become accepted inputs only after validation; a repeat request checks the completion record before doing the work again.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/archive-recovery-dark.svg">
  <img alt="Archive recovery results: 108 payloads, 54 recovered sessions, roughly 158 minutes, and 0.871 GB observed peak process-tree memory" src="assets/archive-recovery-light.svg">
</picture>

*One completed recovery/conversion/validation run: 11.64 GB of compressed archives, with integrity and restart checks retained alongside the outputs.*

<a id="engineering-at-a-glance"></a>

The run processed **464,013,890 reported market events**, recovering **108 payloads across 54 trading sessions** in **157.67 minutes** with **0.871 GB observed peak process-tree RSS**. Six existing sessions were reused to form a 60-date detailed corpus. These results matter because they show a backfill can be bounded by active work rather than by the size of the historical archive.

A **separate retained minute dataset** contains **1,643,940 observations, 4,230 instrument-session partitions, and 2,115 dates**. Those counts describe another corpus, not additional output measured by the recovery benchmark. [Exact measurements and denominators](docs/benchmarks.md) remain available for technical review.

## From historical records to a causal experiment

Reliable files are only the beginning. The research needs the information available at a decision time, with instrument identity, session boundaries, quote age, and missingness intact. I separate causal features from future outcomes so an inference consumer does not need access to the answer it will later be judged against.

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

*The same validated observations feed feature construction and outcome assessment through different contracts. Only causal features reach inference.*

A backward temporal join cannot repair earlier state with a later quote. Nor should an invalid latest quote be replaced with an older valid one and called current. Tests such as future-suffix mutation make these rules observable: changing later data must leave earlier features unchanged. The [data-engineering story](docs/data-engineering.md) explains these decisions and their application to enterprise backfills, reconciliation, and research platforms.

<a id="what-i-built"></a>

## What the models taught me

With this foundation in place, I investigated statistical state models, causal temporal networks, and recurrent market representations. The central question became more demanding than whether a model could fit a complex time series: **does it add useful future information beyond strong current-state, activity, volatility, and time-of-day controls?**

[Trishul](docs/case-studies/trishul.md) explores that question through recurrent memory, latent-state analysis, multi-horizon forecasts, and scenario evaluation. Resetting recurrent state asks whether a model uses history. Comparing it with a strong reference asks whether that history adds useful information. Those are separate experiments, and their answers need not agree.

The research produced meaningful state/history representation and mixed distributional findings. Stronger controls reduced apparent incremental gains; the experiments did not establish qualified directional alpha or economic advantage. That result shaped the next questions rather than being hidden behind a favorable chart. [Research findings](docs/research-findings.md) retain the rejected hypotheses and unresolved comparisons.

## From a forecast to an execution boundary

An accurate description of market activity does not automatically identify a trade. A forecast must survive delay, spread, available liquidity, and the remaining movement at the original endpoint. I keep the research assessment separate from provider, risk, order, and position contracts.

The implementation includes execution interfaces, a PAPER-constrained broker adapter, and a separate virtual shadow runtime with recorded replay checks. The [execution architecture](docs/trading-infrastructure.md) explains duplicate suppression, session handling, restart state, and the boundary between observational research and order submission.

## Run the public demonstration

```sh
python3 -B demo/synthetic_pipeline.py
python3 -B demo/probabilistic_evaluation.py
python3 -B -m unittest discover -s demo -p 'test_*.py' -v
```

The network-free examples use invented observations and Python's standard library. The **23 tests** cover temporal alignment, supported outcomes, deterministic behavior, partitioning, and evaluation arithmetic. They make selected contracts inspectable without distributing private models or restricted observations.

## Explore the work

- [Architecture](docs/architecture.md), [data engineering](docs/data-engineering.md), and [benchmarks](docs/benchmarks.md): how the dataset becomes trustworthy.
- [Quantitative research](docs/quantitative-research.md), [machine learning](docs/machine-learning.md), and [Trishul](docs/case-studies/trishul.md): questions, model families, controls, and interpretation.
- [Trading infrastructure](docs/trading-infrastructure.md) and [options intelligence](docs/options-intelligence.md): downstream contracts and execution constraints.
- [Technology stack](docs/technology-stack.md), [evidence map](docs/evidence.md), and [publication audit](docs/publication-audit.md): implementation detail and measurement provenance.

<a id="system-design"></a>
<a id="implementation-status"></a>

## Scope and research limits

EbisRu is independent personal research, separate from RuruSystems. This public repository contains selected documentation and independently written synthetic examples. The implementation, datasets, fitted artifacts, private feature recipes, and strategy rules remain private; [NOTICE](NOTICE.md) and [license scope](LICENSE) describe the boundaries.

The recovery was serial Python/Arrow/Parquet processing, not a Spark or distributed-cluster benchmark. The model studies are local research with limited, partly historically exposed evaluation populations. Authenticated streaming, current operational deployment, profitable live execution, and prospective alpha qualification are not established. The latest eight-date capture preparation is complete, while its economic comparison remains unscored and the related execution research paused. Detailed status and exposure qualifications remain in the linked evidence documents.

## Related engineering work

[Professional portfolio](https://github.com/abhichkrbrty/abhichkrbrty) · [Data-platform narrative](https://github.com/abhichkrbrty/abhichkrbrty/blob/main/docs/data-engineering.md) · [KalRu software/AI architecture](https://github.com/abhichkrbrty/Kala-Engine).
