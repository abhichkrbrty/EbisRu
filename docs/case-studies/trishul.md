# Trishul — learning an internal model of market behavior

[Research identity](../trishul.md) · [Academic context](../research-context.md#trishul-and-world-model-research) · [Quantitative methodology](../quantitative-research.md)

<a id="system-architecture"></a>
<a id="trishul-what-does-a-market-world-model-actually-learn"></a>

## The original ambition

Trishul investigates whether an artificial observer can develop an internal representation of an evolving market through observation and experience. The objective includes persistent context, perception of developing situations, probabilistic expectation, and possible future trajectories. It is broader than fitting the next return and requires separate tests for each proposed ability.

Conventional features make assumptions explicit but preselect what history reaches a learner. Learned state offers a different hypothesis: a recurrent observer might retain and organize useful information that an instantaneous engineered description misses. It can also learn ordinary persistence, activity, or clock. The research was designed to distinguish these explanations rather than infer understanding from an attractive latent plot.

## The research progression

The first statistical models predicted observable channels and tested residual/contradiction history. Recurrent studies then learned persistent state, examined its trajectories, and constructed conditional futures. Later work changed observation fidelity, perception encodings, history access, and retention objectives to investigate why earlier comparisons did not establish useful anticipation.

This progression produced working models and explanatory experiments. It did not advance a qualified directional or economic model. The substantive finding is more precise: state/history can be represented and even retained more effectively without producing useful incremental future information under the tested controls.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="../../assets/trishul-findings-compact-dark.svg">
  <source media="(max-width: 640px)" srcset="../../assets/trishul-findings-compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/trishul-findings-dark.svg">
  <img alt="Trishul experimental findings distinguish represented state, improved retention, probabilistic scenarios and unresolved predictive increment" src="../../assets/trishul-findings-light.svg">
</picture>

*Qualitative experimental outcomes. The underlying studies have different objectives/populations and are not a version-performance leaderboard.*

<a id="what-was-implemented"></a>

<a id="trishul-market-state-learning-under-strong-controls"></a>

The learned-state implementations still receive selected causal observation channels and explicit support masks. They do not remove feature design or provide an assumption-free view of a market. The distinction being tested is how history is represented and used beyond a current snapshot, not whether the model has escaped all human representation choices.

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

The native path objective can be described by the autoregressive factorization

$$
p_\theta(\Delta x_{t+1:t+H}\mid z_t)
=\prod_{h=1}^{H}p_\theta(\Delta x_{t+h}\mid z_t,\Delta x_{t+1:t+h-1}).
$$

During offline fitting, teacher forcing can supply preceding observed target increments to the decoder; those future values do not enter the current causal encoder state. During free generation, the decoder uses its own sampled previous increments. This difference matters when interpreting likelihood and generated trajectories: a good conditioned step score does not automatically qualify a long free rollout.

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


## Experience, objectives, and the learning curve

The sequence research also compared different amounts of earlier fitting experience on a common later query population. The retained learning curve was essentially flat for the declared anticipation measures. That result limited the explanation that the tested candidate simply needed the additional experience already available in that experiment.

It does not establish an asymptotic limit or show that larger, differently sourced training could never help. Together with the reset, probe, and stronger-control results, it made objective alignment and incremental information more specific research questions than a generic request for more memory or more epochs.

## A retention intervention that changed the interpretation

The later history-retention experiment kept the reference encoder's input/state architecture while changing the training objective toward reconstruction of the observed past. It improved historical reconstruction relative to the prediction-trained reference on its development assessment. The strong engineered context reference still reconstructed the declared history targets better, and the matched future-prediction combination did not advance. The gain is within the learned-state family, not superiority to the strongest reference.

The two outcomes answer different questions. The first shows that retention is affected by the objective and that more history became recoverable. The second shows that this change did not establish the intended future-information benefit. Decoder, seed, and exposure differences limit attribution to the objective alone, and historically exposed dates limit independent confirmation.

This does not prove that historical information is useless. It shows why “give the model more memory” is not a sufficient research explanation. The next hypothesis must identify which information is missing, how it should be learned or accessed, and why the existing strong reference cannot already use it.

## Comparison with existing research

World models and latent-dynamics research provide a useful vocabulary for state and possible futures. Trishul's inspected models are observational recurrent learners, not a replication of an action-conditioned stochastic state-space planner. No actor/critic policy trained through imagined market interactions has been qualified.

Predictive representation learning provides another comparator for the choice of learning objective; probabilistic forecasting provides established distribution machinery. These connections locate the work in a field rather than establish novelty or equivalence. The [related-research assessment](../research-context.md#trishul-and-world-model-research) gives the primary references and comparison boundaries.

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
