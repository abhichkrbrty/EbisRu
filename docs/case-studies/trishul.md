# Trishul: what does a market world model actually learn?

[Quantitative research](../quantitative-research.md) · [Machine learning](../machine-learning.md) · [Evidence](../evidence.md)

A market contains persistent structure: activity rises and falls, liquidity changes, volatility clusters, and observations depend on what came before. I developed Trishul within EbisRu to investigate whether a learned state could represent that evolving context and improve forecasts of what happened next.

The interesting question was not simply whether a recurrent network could remember. It was whether its memory provided information that a strong description of the current market did not already contain. That distinction led to a series of statistical, recurrent, and native observational-model experiments, with explicit interventions on history, delivery, and readout.

The work demonstrated nontrivial state and accessible history. It also showed how much harder it is to establish useful incremental anticipation: stronger controls reduced apparent gains, and the studies did not advance a qualified directional or economic model. This case study explains the modeling work and how those conclusions were reached.

<a id="system-architecture"></a>

<a id="what-was-implemented"></a>

<a id="trishul-market-state-learning-under-strong-controls"></a>

## From observations to a latent market state

Each observation belongs to a causal session sequence. Its contract carries source, availability, and support: what was observed, when it could have been known, and which fields or outcomes are defined. Features and future assessment data are constructed separately. This makes it possible to change an outcome reader without changing the inputs a model was allowed to see.

The recurrent sequence implementation uses a gated recurrent unit (GRU) and projection heads. At observation $t$, an encoder updates a hidden state using the previous state and the current causal input:

$$
z_t = f_\theta(z_{t-1}, x_t).
$$

Here $z_t$ is a compact learned representation, not a manually assigned market regime. The sequence model projects it into multi-horizon, multi-channel distribution parameters, including location and positive scale. Different horizons ask about different future intervals; a forecast at one horizon cannot silently inherit support from another.

```mermaid
flowchart TB
    O[Causal inputs and support] --> E[GRU encoder]
    S[Prior recurrent state] --> E
    E --> Z[Latent state]
    Z --> H[Sequence forecast heads]
    Z --> N[Native path decoder]
    H --> D[Marginal forecasts]
    N --> P[Future path samples]
    D --> V[Matched evaluation]
    P --> V
    Y[Separate future outcomes] --> V
```

*The sequence and later native models are distinct implementations. This diagram shows their shared causal boundary without treating their heads or results as interchangeable.*

Later native work separates encoding from path prediction. A recurrent encoder produces state; an autoregressive decoder conditions subsequent path steps on that state and preceding decoder inputs. Positive distribution scales and seeded sampling support probabilistic path assessment. Early empirical/hybrid scenario references remain a separate family from these native decoder samples.

Session carry, resets, gaps, serialization, and observation delivery are part of the model contract. Offline fitting changes learned parameters; updating runtime state with a new observation changes the information represented by those parameters. Carrying state forward is not online weight training.

<a id="scientific-progression"></a>

## Why statistical controls came first

A recurrent model can recover time of day, recent activity, or volatility from history. Those are useful representations, but they are also explanations for an apparent forecasting improvement. To attribute value to the learned representation, I needed controls that already described those effects well.

The research progressed from statistical observational models to recurrent sequences, trajectory/scenario analysis, and native observation and history-access studies. Comparisons included persistence, regularized readouts, dynamic-state/scale/clock controls, and matched frozen references. Where appropriate, learned and engineered representations used a common readout class so the comparison did not simply reward a more flexible downstream model.

The consequence was productive: improvements against restricted controls were less convincing after stronger controls were introduced. That narrowed the claim from “the model found new anticipation” to “the model represents persistent market information,” and suggested more specific interventions to distinguish the two.

## Experimental design: change one information source at a time

<a id="what-memory-ablations-establish"></a>

### Recurrent memory and reset experiments

A reset experiment replaces carried state at a declared point while holding the observation and assessment contract fixed. If the forecasts or decoded history change, the recurrent state was doing something. A snapshot or direct-history comparison helps locate what information is accessible and whether the result depends on the way history was delivered.

That first result is about **memory use**. The harder comparison asks whether resetting state changes performance *after* strong current-state controls are available. In the inspected sequence work, latent-only behavior could respond noticeably to resets while the incremental effect under stronger controls was much smaller. The recurrent candidate did not meet its primary advancement criteria and was retired without promotion.

This is a useful distinction for any stateful model. A representation can retain a great deal of history while adding little to the specific future target under evaluation.

### Latent trajectories and probes

Frozen readouts ask which properties can be recovered from an already learned state. Trajectory analysis asks how those states evolve and recur. These tools revealed structure and accessible history, but interpretation required controls for clock, activity, and volatility. A cluster that persists is not automatically a new market mechanism; current-cluster persistence is itself a strong forecasting reference.

Low-rank or persistent latent behavior also needs interpretation rather than a label. It can reflect redundancy, stable regimes, or the task's information demands. Descriptive structure must be distinguished from incremental future information.

### Delivery, compression, and access interventions

Later native and perception studies investigated whether sparse observation delivery, state compression, or restricted history access hid useful information. Full-versus-sparse delivery checks, retention interventions, and direct-history references separated information availability from representation quality. These studies produced engineering and diagnostic evidence without establishing a useful incremental forecasting advantage over the declared references.

<a id="research-protocols"></a>

<a id="scenarios-and-calibration"></a>

## How forecasts were evaluated

Chronological fitting and earlier-only transforms/calibration preserve the direction of information flow. Later query populations, supported target keys, primary comparison families, and practical-effect criteria were declared separately. A method is compared on the same supported outcomes as its reference; missing outcomes cannot become convenient negatives or disappear differently for each model.

The evaluation distinguishes several objectives:

| Objective | Assessment question |
| --- | --- |
| Market-state representation | Does the state encode present structure or preceding observations? |
| Probabilistic forecasting | Do distributions assign useful probability to supported future outcomes? |
| Uncertainty | Are coverage and interval width appropriate on the declared population? |
| Direction | Does the method improve the sign prediction of the declared future movement? |
| Execution-aware opportunity | Is useful movement left after delay and costs at the original endpoint? |

Likelihood, proper distribution scores, Brier scores, coverage/width, point error, direction, event recognition, false alarms, and remaining movement answer different questions. Broad intervals can cover frequently without being sharp. Better marginal likelihood need not improve direction, and calibrated marginal forecasts do not establish a coherent joint order-book model.

The public [synthetic evaluation example](../../demo/probabilistic_evaluation.py) makes general score arithmetic, matched support, and delayed-endpoint rules executable. It is independently written and does not reproduce a private forecasting model.

<a id="engineering-lessons"></a>

## What the findings mean

The main accomplishment was building a research system capable of separating competing explanations. A state could be shown to retain history; a strong reference could explain much of its apparent predictive contribution; an economic assessment could remain unqualified even when some statistical or descriptive behavior was meaningful.

Across the research families, the record supports the following interpretation:

- **Statistical state models:** recurrence and structure were measurable, while stronger controls weakened claims of incremental anticipation.
- **Recurrent sequences:** memory use was measurable; the primary advancement criteria were not met.
- **Latent trajectories and scenarios:** descriptive regimes and scored alternative futures existed, without a stable qualified predictive advantage.
- **Native/history-access work:** meaningful accessible history and delivery diagnostics did not establish superiority on the declared future outcomes.
- **Later relational diagnostics:** some supported practical hypotheses were rejected; other contrasts remained inconclusive under support and uncertainty limits.

These results changed the research questions. More memory capacity alone would not resolve a comparison already explained by current-state controls. More visually plausible scenarios would not resolve calibration, joint coherence, or executable remaining movement. Stronger evidence would require a narrowly frozen question and an appropriate new confirming population.

## Execution and economic boundary

Recognition, direction, and tradability are different targets. Delay consumes part of the original forecast horizon; resetting the endpoint after delay changes the question. Midpoint movement is not a fill, and recorded spread is only part of the cost of execution. Queue position, hidden depth, slippage, impact, and an authenticated arrival clock require their own qualification.

The wider [execution foundation](../trading-infrastructure.md) has provider, risk, and order contracts, while Trishul's assessments remain research outputs. A model was not promoted because its latent paths looked informative.

<a id="latest-preparation-is-not-completed-economic-qualification"></a>

<a id="rights-reproducibility-and-omissions"></a>

## Limitations and current research status

The studies use modest, dependent date populations. Date-cluster uncertainty, paired comparisons, multiplicity controls, and practical-effect criteria matter because many nearby rows do not create many independent experiments. Some retained chronological evaluation dates were historically exposed during development; they are not untouched prospective evidence. Directional results were weak, and neither profitable live trading nor independent economic advantage was established.

The latest inspected December 9 record completes targeted capture preparation on eight additional dates. Its economic comparison is **unscored**, and the related execution research remains paused. Some proposed new fits retain separate source-permission gates. Frozen-output diagnostics are not a newly fitted model.

Private records retain protocols, exposure manifests, checkpoint/transform identity, prediction seals, per-date comparisons, corrections, and scientific decisions. Public reproduction covers the synthetic contracts, not the original market experiments. No private code, dimensions, fitted parameters, target recipes, strategy thresholds, licensed observations, or market-derived score tables/charts are distributed. The diagram and equations communicate general architecture; qualitative findings preserve the scientific outcome within those boundaries.

## Continue reading

[Research methodology](../quantitative-research.md) · [Earlier causal temporal network](../machine-learning.md) · [Research findings](../research-findings.md) · [Evidence E11](../evidence.md) · [Quantitative portfolio narrative](https://github.com/abhichkrbrty/abhichkrbrty/blob/main/docs/quantitative-research.md).
