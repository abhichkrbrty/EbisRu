# EbisRu

**Quantitative intelligence & systematic trading research**
An independent research environment by [Abhi Chakraborty](https://github.com/abhichkrbrty).

EbisRu exists to investigate whether observations of market behavior contain useful predictive information—and whether that information survives the conditions of an executable decision. I built it as a complete research-to-execution environment so that a promising idea could be examined across its mathematical assumptions, historical evidence, uncertainty, risk, and operational consequences.

The objective is positive expectancy after realistic costs and risk. The research does not assume that such an edge has been found.

[Research journey](docs/quantitative-research.md) · [Trishul: artificial market understanding](docs/trishul.md) · [Industry and academic context](docs/research-context.md) · [Execution architecture](docs/trading-infrastructure.md)

<a id="about-this-portfolio"></a>
<a id="building-the-data-foundation"></a>
<a id="engineering-at-a-glance"></a>
<a id="explore-the-work"></a>
<a id="from-a-forecast-to-an-execution-boundary"></a>
<a id="from-historical-records-to-a-causal-experiment"></a>
<a id="implementation-status"></a>
<a id="market-data-systems--quantitative-research--machine-learning"></a>
<a id="related-engineering-work"></a>
<a id="run-the-public-demonstration"></a>
<a id="scope-and-research-limits"></a>
<a id="system-design"></a>
<a id="what-i-built"></a>
<a id="what-the-models-taught-me"></a>

## Begin with the question, then choose the machinery

My early work reproduced conventional strategy families and built controls for evaluation, costs, chronology, and walk-forward research. The purpose was to learn which explanations survived scrutiny before adding a more elaborate intelligence system.

That led through several approaches. Statistical state models tested whether market behavior had recurring structure. Conditional experiments asked whether those states improved existing decisions. Temporal and pattern research examined order and shape instead of treating a market as a set of isolated indicators. Later trade/quote and microstructure work investigated the observations that price candles compress away.

This progression mattered because the results were different at each level. A stable regime was a useful description, but it did not establish incremental expectancy. A pattern could look coherent after completion without being distinguishable early enough to act. A model could predict activity or movement scale while remaining weak on direction.

## A laboratory for the whole decision

```mermaid
flowchart TB
    O[Market observations] --> R[Causal representations]
    R --> S[Statistical hypotheses and controls]
    R --> T[Temporal and neural models]
    R --> W[Trishul: learned internal state]
    S --> E[Matched evaluation and uncertainty]
    T --> E
    W --> E
    E --> D[Delay, costs and remaining opportunity]
    D --> Q[Risk and PAPER execution contracts]
    E --> H[Reject or refine the research hypothesis]
    H -. new frozen experiment .-> S
```

*Research and execution are separate decisions. A fitted model or a favorable descriptive result does not automatically authorize a trade.*

I implemented market-data adapters, causal observation/feature/outcome boundaries, statistical and neural research paths, an experiment registry, chronological evaluation, and provider-independent execution interfaces. Risk checks, order identity, reconciliation, and restart state make the execution side concrete. A separate virtual shadow runtime supports recorded replay without a broker order sink.

These components let me ask a financial question without binding its answer to one broker, data vendor, backtesting engine, or model architecture. The payoff is architectural flexibility and a clear research boundary; comparative platform-speed or profitability superiority has not been measured.

## Trishul: from indicators toward an internal market model

The most ambitious line asks whether an artificial system can learn the evolving structure of a market through observation and experience. Trishul studies recurrent state, historical information, developing formations, probabilistic forecasts, and alternative future trajectories.

Its contribution is a series of working models and controlled interventions that distinguish **what a model represents** from **what that representation adds**. Memory experiments showed meaningful retained information. Strong current-state controls explained much of the apparent increment, and improved reconstruction of history did not establish better anticipation.

That is a scientific result about the tested candidates and objectives. It motivates more specific questions about information accessibility, perception, target design, and action timing. It does not establish that all market-state learning is futile.

[Explore Trishul as a research program](docs/trishul.md) or read [the detailed experiment case study](docs/case-studies/trishul.md).

## Significant accomplishments

- Built a research-to-execution environment spanning conventional strategies, structural state discovery, temporal models, microstructure, recurrent representations, and risk/execution contracts.
- Found recurring statistical structure, then tested—and rejected stronger usefulness claims that did not survive conditional and information comparisons.
- Implemented feature-only neural inference and recurrent/path-model research with explicit chronology, support, memory, and scenario semantics.
- Separated memory retention, uncertainty, direction, and executable opportunity through experiments rather than treating them as one measure of “intelligence.”
- Built the historical data foundation needed to investigate those questions at finer resolution. Scale and resource measurements support that work in the [data-engineering case study](docs/data-engineering.md) and [benchmark ledger](docs/benchmarks.md).

## Where this sits in the field

Market microstructure research motivates attention to changing quotes and order flow; recurrent forecasting and world-model research motivate learned temporal representations. Mature trading engines already provide extensive execution and backtesting machinery. EbisRu concentrates on an independently controlled research/intelligence layer with narrow execution interfaces. [The comparative assessment](docs/research-context.md) distinguishes those established ideas from my design choices and the actual experimental findings.

## Inspect the work

[Quantitative methodology](docs/quantitative-research.md) · [Machine learning](docs/machine-learning.md) · [Research findings](docs/research-findings.md) · [System architecture](docs/architecture.md) · [Options intelligence](docs/options-intelligence.md) · [Data engineering](docs/data-engineering.md)

The public [synthetic demonstrations](demo/README.md) exercise causal alignment and probabilistic evaluation without private research data:

```sh
python3 -B demo/synthetic_pipeline.py
python3 -B demo/probabilistic_evaluation.py
python3 -B -m unittest discover -s demo -p 'test_*.py' -v
```

## Current position and scope

EbisRu is independent personal research, separate from RuruSystems. Public content contains selected methodology, architecture, qualitative findings, and independently written demonstrations. Private source, restricted data, fitted artifacts, and strategy rules are excluded under [NOTICE](NOTICE.md) and the [license scope](LICENSE).

The experiments have not established qualified prospective directional alpha or profitable live execution. Later dates were partly exposed during development, and small dependent populations limit inference. Some additional learning is source-permission gated. The latest targeted capture preparation is complete, while its economic comparison remains unscored and related execution research paused. Detailed [evidence](docs/evidence.md) and [findings](docs/research-findings.md) retain these distinctions.

[Professional research portfolio](https://github.com/abhichkrbrty/abhichkrbrty) · [Interactive research lineage: KinetRu](https://github.com/abhichkrbrty/Kinetru)
