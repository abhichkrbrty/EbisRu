# Trishul: market-state learning under strong controls

[Quantitative research](../quantitative-research.md) · [Machine learning](../machine-learning.md) · [Evidence](../evidence.md)

Trishul is a series of private EbisRu observational-model experiments. The question is whether a causal market representation learns information about future development that strong existing state controls do not already capture. The scientific record contains completed models, memory interventions, scored scenarios, rejected hypotheses and explicitly blocked follow-up fits.

**Finding:** learned market state and accessible history are supported by the inspected experiments. Independently qualified directional alpha and economic advantage are not established. This is a research case study, not a trading-model release.

## System architecture

```mermaid
flowchart TB
    O[Causal observations with source / availability / support] --> E[Recurrent or native observational encoder]
    E --> S[State with explicit carry, reset and gap semantics]
    S --> H[Multi-horizon probabilistic heads]
    S --> P[Frozen probes and history-access tests]
    S --> A[Reset / snapshot / access interventions]
    H --> D[Scored future distributions and scenarios]
    B[Strong causal controls and matched references] --> V[Matched date-level evaluation]
    D --> V
    P --> V
    A --> V
    Y[Separate supported future outcomes] --> V
    V --> R[Uncertainty, multiplicity and practical-effect decisions]
    R --> N[No advancement / inconclusive / further evidence needed]
```

This diagram describes verified research components at a public-safe level. It excludes architecture sizes, private target definitions, strategy rules, fitted parameters and restricted data.

## What was implemented

The source includes statistical world-model baselines, a recurrent sequence model, later native observational models, versioned assessment contracts, causal state observers, serialization/restart, fitting/calibration boundaries, frozen readouts and path/scenario evaluation. Related packages contain native/full-versus-sparse delivery checks, perception alternatives, direct-history/retention interventions and later fixed cross-market diagnostics.

Offline fitted parameters and causal runtime state are different. Carrying observation history forward does not mean a model trains its weights online during trading. The research-only assessment contract is not a broker action or an accepted trading signal.

## Scientific progression

| Stage | Question and implemented test | Recorded decision |
| --- | --- | --- |
| Statistical observational baselines | Do surprises/history add information beyond dynamic state, scale and clock? | Apparent restricted-control improvements did not establish incremental anticipation after stronger controls |
| Recurrent sequence model | Does retained latent context improve matched future outcomes? | History use was measurable, but primary advancement criteria were not met; candidate retired without promotion |
| Trajectory / scenario analysis | Are recurring latent paths and alternative futures useful and calibrated? | Descriptive regimes and empirical/hybrid scenarios existed; materially stable predictive advantage was not established |
| Native observation and memory studies | Is information lost through sparse delivery, compression or limited history access? | Engineering and diagnostic evidence was produced; nontrivial accessible history did not establish useful incremental future information |
| Later remaining-development work | Can a matched newly fitted comparison resolve whether representations contain actionable remaining information? | Some requested fits were source-rights blocked; frozen-output diagnostics are not a newly trained model |
| Later relational diagnostics | Do synchronized/native context contrasts add information beyond declared controls? | Some supported practical effects were excluded; other results remained inconclusive; no qualified incremental capability advanced |

These are distinct experiments, not a sequence of successful production upgrades. Earlier results and corrections remain in the private record.

## Research protocols

Completed recurrent work used chronological fits, earlier-only transforms/calibration, fixed later query populations and matched controls. Some retained later evaluation dates were already exposed during development. They are not presented as independent untouched out-of-sample qualification.

Evaluation includes Brier/proper distribution scores, marginal likelihood, coverage and interval width, point/direction outcomes, event recognition, false alarms, lead time and remaining movement after delay. Date-cluster uncertainty and multiplicity/practical-effect decisions are evaluated separately from aggregate score improvements.

Current research contains only a modest number of dependent date clusters. A dense observation stream cannot manufacture independent sample size. A favorable retrospective example or rare selected alert slice cannot replace the frozen primary family.

## What memory ablations establish

Reset/snapshot comparisons and history decoding can show that state carries preceding observations. Strong current-state controls and matched readouts ask a harder question: whether that retained history adds information useful for the declared future target.

The inspected sequence study found that latent-only behavior could change under resets while the incremental effect after strong controls was much smaller. That is evidence of history use, not a proof of new economic intelligence. Native studies similarly separated accessible history from superiority over an engineered reference.

Latent probes can recover clock, activity or volatility. These nuisance explanations must be considered before assigning a latent coordinate a new market mechanism. Persistent/low-rank representations are not automatically collapsed, interpretable or predictive.

## Scenarios and calibration

Early scenario references were empirical/hybrid constructions, not a validated neural market simulator. Later native models had their own path distributions and contracts. Public descriptions do not collapse those architectures into one claimed result.

A forecast distribution must be scored, including calibration/support, original endpoint and cross-horizon coherence. Visually plausible paths or improved marginal likelihood do not establish a joint order-book likelihood, tradable direction, or remaining executable opportunity. The [synthetic scoring example](../../demo/probabilistic_evaluation.py) illustrates general arithmetic and support rules without copying a private model.

## Execution and economic boundary

Market-state recognition, future movement occurrence, direction and tradability are different outcomes. Delay can consume the observed move. Midpoint and recorded-spread diagnostics remain incomplete execution models. No proof of live fills, queue behavior, market impact, profitable broker execution or institutional deployment follows from these studies.

The broader [execution foundation](../trading-infrastructure.md) is separate from research-only Trishul assessments. No model was promoted merely because its state or scenarios looked informative.

## Latest preparation is not completed economic qualification

The latest inspected December 9 closeout records complete capture readiness on eight additional targeted dates. This is isolated data preparation: the economic comparison was not scored and the execution research program remained paused. It partly resolves the earlier missing-data gate; it does not retroactively qualify an earlier model or establish an economic edge. Further fitting still has its separate source-permission and experiment-authorization gates.

## Rights, reproducibility and omissions

The review inspected current source packages, saved experiment/final reports, validation records, exposure manifests and later scientific decisions through 9 December 2026. No private training, provider call, market-data retrieval or broker action was run to prepare this page.

Later records explicitly block some new learning pending source permissions and missing confirming data. This public page does not authorize those activities. It publishes no weights, private source, feature recipes, exact model dimensions, strategy thresholds, raw observations, market-derived score tables or licensed charts. Qualitative decisions and general methodology are summarized; numerical research evidence remains available only within appropriate disclosure boundaries.

Public reproducibility is limited to the independently written synthetic pipeline and evaluation contracts. Full model reproduction requires the private implementation and applicable source rights.

## Engineering lessons

1. Keep observation delivery, latent state, targets and execution contracts distinct.
2. Test memory use and incremental predictive value as separate hypotheses.
3. Compare against the strongest justified causal reference on exactly matched support.
4. Preserve uncertainty, dependence, exposure and negative findings.
5. Treat a permission-blocked experiment as unexecuted, and a failed practical hypothesis as useful evidence.
