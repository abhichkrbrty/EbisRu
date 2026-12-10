# EbisRu — quantitative intelligence and systematic research

[Project](../README.md) · [Trishul research identity](trishul.md) · [Comparative context](research-context.md) · [Trading infrastructure](trading-infrastructure.md)

The original objective is to discover predictive information, test whether it survives stronger explanations, and assess whether it can support a systematic decision after realistic costs and risk. The implementation covers the complete lifecycle so that a forecast can be challenged before it reaches execution.

The research progressed from conventional strategy controls and tournaments to recurring statistical states, conditional information tests, ordered morphology, temporal/neural models, microstructure, and Trishul's internal-state hypothesis. Those stages asked different questions. Structural regularity was found; stronger conditional usefulness was not thereby established. Later models investigated the evolution inside a situation rather than assuming a regime label explained it.

This document retains the mathematical and experimental protocols beneath that journey. Its contribution is a testable research process and the findings it produced, not a claim that independent implementation creates a novel trading theory. [Industry and academic context](research-context.md) distinguishes internal comparisons from results reported in the literature.

<a id="quantitative-research--trading-engineering"></a>

## 1. Research questions

- Can trade/quote and time-series state add information beyond price history, activity, volatility and clock controls?
- Do latent histories or recurrent observations improve future distributions, rather than merely encode persistent current state?
- Is uncertainty calibrated on a matched population and at the original decision horizon?
- Does any apparent lead survive decision delay, spread, missing liquidity and remaining-movement constraints?
- Which hypotheses fail practical-effect and uncertainty criteria, and what evidence would change that conclusion?

## 2. Market data infrastructure

The [data-engineering case study](data-engineering.md) covers provider adapters, archive recovery, validation, bounded processing and restart-safe partitions. The [benchmarks](benchmarks.md) distinguish a 464-million-record event recovery from a separate 1.64-million-observation minute dataset.

Inspected research includes trades, best quotes, spread, quote age, displayed touch size and pressure proxies. Historical best-quote reconstruction is conditional on provider semantics, ordering and freshness. It is not a complete exchange order book, a fully restated consolidated tape, verified aggressor identity, or proof of executable fills. Invalid newest quotes do not authorize searching backward for stale valid state.

Instrument identity, adjustment policy, source provenance and session calendars belong to data contracts. The retained studies use small declared instrument populations. Broad survivorship-bias elimination is not claimed: constituent research needs point-in-time membership/weights and justified historical availability, rather than today's constituents applied backward.

## 3. Mathematical and statistical methodology

Let $\mathcal{F}_t$ contain information available by decision time $t$. A forecast for horizon $h$ must be measurable with respect to $\mathcal{F}_t$; a later observation cannot repair an earlier feature. A backward as-of join selects an observation with both event and information-availability constraints satisfied.

For supported binary outcomes, the Brier score is

$$
\operatorname{BS}=\frac{1}{n}\sum_{i=1}^{n}(p_i-y_i)^2.
$$

For a forecast sample $x_1,\ldots,x_m$ and scalar outcome $y$, empirical CRPS is

$$
\operatorname{CRPS}=\frac{1}{m}\sum_{j=1}^{m}|x_j-y|
-\frac{1}{2m^2}\sum_{j=1}^{m}\sum_{k=1}^{m}|x_j-x_k|.
$$

These are standard evaluation definitions, not private alpha formulas. Proper scores, interval coverage/width, likelihood, point error, event recognition, direction and economic outcomes answer different questions. Improved marginal density is not automatically improved directional prediction or a coherent joint market simulator.

Feature families include past returns, volatility, slopes, observed ranges, session-relative coordinates and qualified microstructure proxies. Exact feature combinations, fitted coefficients, strategy parameters and trading thresholds remain private.

## 4. Model architecture

Completed work includes clustering/mixtures/HMMs, regularized regression and logistic controls, causal temporal convolutional models, and recurrent observational market models. [Machine learning](machine-learning.md) describes the earlier completed temporal-network experiment; [Trishul](case-studies/trishul.md) covers subsequent latent/history, scenario and memory interventions.

Model inference consumes causal features independently of outcome readers. Temporal/session boundaries, support masks, transformation fitting and representation fingerprints are part of the implementation, not afterthoughts added to a chart.

## 5. Experimental protocols

- Freeze the research population, target semantics, baselines, primary comparison family and practical-effect criteria before scoring.
- Fit transformations, vocabularies, model parameters and calibration using their declared earlier populations.
- Preserve session boundaries; do not create fictitious overnight transitions or silently extend a delayed forecast's endpoint.
- Match target-specific supported keys across methods. Missing/undefined outcomes remain unknown.
- Purge overlapping windows where the protocol requires it. Later feature/label windows must not contaminate earlier fits.
- Use date/session clusters, paired comparisons, uncertainty intervals and multiplicity controls; nearby rows and correlated instruments are dependent.
- Retain exposure history. A chronological later segment that has been repeatedly inspected is development evidence, not untouched qualification.
- Test future-suffix mutation, serialization/restart, batch/incremental parity and outcome-reader denial where implemented.

The public account does not claim that every old experiment had a pristine untouched holdout. The exposure limitations are retained explicitly.

## 6. Baselines

Inspected comparisons use constants/base rates, persistence, momentum, ridge/logistic models, statistical state models, strong engineered dynamic-state/clock controls, and matched frozen references. Trishul adds reset/snapshot/history-access interventions to ask whether memory contributes beyond those controls.

A weak baseline can make a stateful model look impressive while leaving incremental information unestablished. The selected strongest reference, common readout class and matched supported population must be reported with each comparison.

## 7. Results and scientific decisions

| Research family | Verified high-level result | Interpretation |
| --- | --- | --- |
| Statistical state discovery | Recurrence and stable structure can exist without useful incremental outcome information | Descriptive regimes are not automatically signals |
| Causal movement networks | Some distributional improvements; weak direction and inconsistent gains from richer inputs | No dependable trading intelligence established |
| Recurrent observational models | Nontrivial history/context is represented; state resets can matter | Memory use does not prove incremental anticipation |
| Latent trajectories and scenario references | Descriptive structure and scored alternative futures; primary advancement criteria not met | Neither a qualified directional model nor a validated full-book simulator |
| Later native/cross-market diagnostics | Some fixed practical hypotheses rejected; other contrasts inconclusive under support/uncertainty limits | No qualified incremental capability advanced |
| Later proposed fitted comparisons | Some new learning blocked by source-rights gates or missing confirming populations | A blocked fit is not a completed new model |

[Research findings](research-findings.md) and [Trishul](case-studies/trishul.md) preserve the negative results. Numerical market-derived prediction/economic tables are not redistributed. The public [evaluation example](../demo/probabilistic_evaluation.py) demonstrates score arithmetic and temporal/support contracts on invented inputs only.

The latest December 9 record completes an eight-date targeted capture preparation, while its economic comparison remains unscored and the related execution program paused. This updates the earlier missing-data finding without converting data availability into scientific or economic qualification.

## 8. Execution constraints

Midpoint movement is not a fill. Quote-side diagnostics still omit queue position, hidden depth, full slippage, market impact and a verified live arrival clock. Delay consumes part of the original horizon; selecting favorable examples after seeing outcomes is diagnostic, not a causal execution rule.

The implementation has provider-independent execution ports, risk checks and a PAPER-constrained broker adapter. A separate virtual shadow runtime has recorded local replay evidence and no broker order sink. Authenticated streaming and current operational trading qualification are not established. [Execution architecture](trading-infrastructure.md).

## 9. Negative findings and limitations

No profitable live strategy, institutional deployment, independent prospective alpha qualification, universal survivorship control or fully reconstructed executable market path is claimed. Calibration gains, latent decodability and favorable historical examples cannot substitute for the frozen primary decision.

Private research records flag unresolved permission gates for some further model fitting. This document reports that recorded constraint without interpreting or granting provider rights. Raw licensed data, fitted artifacts and proprietary logic are excluded.

## 10. Reproducibility

The private research retains frozen protocols, population/exposure manifests, source/completion hashes, saved checkpoints and transform identity, prediction seals, per-date comparisons, corrections and preservation receipts. These provide a technical walkthrough trail; the full market experiments are not publicly reproducible without private code and appropriate data rights.

Public examples are independently written, network-free and entirely synthetic:

```sh
python3 -B demo/synthetic_pipeline.py
python3 -B demo/probabilistic_evaluation.py
python3 -B -m unittest discover -s demo -p 'test_*.py' -v
```

See [evidence scope](evidence.md) for inspected sources and what was actually run for this portfolio.

## 11. Future research directions

Conditional on source permissions and separately authorized acquisition: a narrowly frozen matched test of remaining-development distributions against strong causal controls, genuinely untouched/prospective dates, supported point-in-time cross-instrument inputs, and execution qualification with explicit costs. Additional model capacity or more impressive visualizations alone would not resolve the current scientific gaps.
