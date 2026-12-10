# EbisRu and Trishul in quantitative and machine-learning research

[Project](../README.md) · [Quantitative methodology](quantitative-research.md) · [Trishul](trishul.md)

## Original objective

EbisRu asks whether predictive information can be discovered, independently assessed, and connected to a systematic decision after costs and risk. Trishul investigates a more specific hypothesis within that program: a learned internal market state may retain and organize information that a fixed current-state description misses.

These are research objectives. A completed system makes them testable; it does not settle them by existing.

## Existing approaches and what they motivated

**Trading engines and research platforms.** [LEAN](https://github.com/QuantConnect/Lean) is an established modular, event-driven engine supporting backtesting and live trading. EbisRu chose narrow market-data/execution ports around an independently controlled intelligence and research layer. This is a scope and dependency choice, not evidence that a custom foundation is faster, more realistic, or more complete than an established engine.

**Market microstructure.** [Cont, Kukanov, and Stoikov](https://arxiv.org/abs/1011.6402) relate short-interval price changes to changes at the best quotes and order-flow imbalance. This provides context for studying information that candles omit. EbisRu's provider-conditioned trades/quotes do not reproduce that paper's population or certify a full consolidated order book. Association with contemporaneous price changes also differs from advance prediction after latency.

**Learned market representations.** [DeepLOB](https://arxiv.org/abs/1808.03668) combines spatial order-book processing with temporal modeling. It is a relevant example of representation learning for financial prediction. The EbisRu studies use different observations, instruments, targets, splits, and controls; no matched DeepLOB benchmark or result transfer is claimed.

**Selection bias.** [Bailey and colleagues' work on backtest overfitting](https://carmamaths.org/resources/jon/backtest2.pdf) explains why searching many candidates complicates historical evidence. EbisRu uses frozen comparisons, rejection records, temporal protocols, and dependence-aware uncertainty. It does not claim to have implemented that paper's complete PBO/CSCV procedure or to have eliminated selection bias.

## Trishul and world-model research

| Research line | Connection to the question | Important boundary |
| --- | --- | --- |
| [World Models — Ha & Schmidhuber](https://arxiv.org/abs/1803.10122) | Compressed temporal representations and generated possible experience | Trishul has not trained a qualified controller inside a simulated market |
| [PlaNet — Hafner et al.](https://arxiv.org/abs/1811.04551) | Learned latent dynamics under partial observability | Its action-conditioned stochastic state-space planning differs from the inspected Trishul GRU/path models |
| [DreamerV3 — Hafner et al.](https://arxiv.org/abs/2301.04104) | Imagined trajectories used to improve behavior in control tasks | No equivalent reward-learning, actor/critic, environment interaction, or control benchmark is established here |
| [Contrastive Predictive Coding](https://arxiv.org/abs/1807.03748) | Learning representations through a predictive latent-space objective | A conceptual comparator and possible protocol direction; no completed qualified CPC replication is claimed |
| [DeepAR](https://arxiv.org/abs/1704.04110) | Recurrent probabilistic forecasting across time series | Shared probabilistic/temporal ideas do not imply the same model, data setting, or forecasting gains |

The term world model describes the Trishul research ambition, not architectural equivalence to a recurrent state-space model with learned stochastic transitions. The inspected sequence implementation is a recurrent observational model with distribution heads; later native work adds a separate path decoder. Financial observations also do not supply the controllable, repeatable environment available in many model-based reinforcement-learning experiments.

## Perception and representation are a separate hypothesis

[Jiang, Kelly, and Xiu’s chart-image research](https://doi.org/10.1111/jofi.13268) provides context for studying representations of price history. [TS2Vec](https://arxiv.org/abs/2106.10466) offers another example of learning time-series representations. These motivate comparisons, not a claim that Trishul reproduced their methods or results.

[Representation-learning literature](https://arxiv.org/abs/1206.5538) motivates studying encoding and objective together. [Locatello and colleagues](https://jmlr.org/papers/v21/19-976.html) also caution against treating an unsupervised representation as uniquely identified semantic factors without the necessary assumptions. These are conceptual guides, not evidence that the financial experiments establish disentanglement.

The original perception investigation asked whether a finite learner’s encoding and objective explain earlier failures. Numerical, visual, and geometric views must preserve the same source information, normalization, masks, capacity, and temporal opportunity. A chart rendering supplies no additional observation by itself. The latest public account does not claim a completed qualified replication of chart-image return prediction, TS2Vec, or CPC.

## What was actually distinctive in the experiments

The program separated several tests that can otherwise be conflated: whether state represents history, whether memory is causally used, whether it adds future information beyond strong controls, whether forecast uncertainty is appropriate, and whether a decision leaves executable opportunity.

Memory resets, frozen readouts, matched-capacity/history-access references, retention-objective changes, and full-versus-sparse observation comparisons were concrete interventions. Their value is explanatory: they help distinguish a weak representation from information already captured by ordinary controls or a target poorly aligned with the intended capability.

## Direct comparative findings

Internal comparisons—not literature leaderboards—support the main findings. Recurring statistical states survived structural checks, while later conditional usefulness tests did not establish an edge. Recurrent state carried history; stronger controls reduced apparent predictive increment. A retention intervention improved historical reconstruction relative to its prediction-trained reference, without advancing the tested future-prediction combination. Some perception and relational contrasts rejected their fixed practical hypotheses; others remained uncertain.

These studies differ in populations and objectives. They are not one longitudinal benchmark, and their scores cannot be assembled into a ranking of versions. The [case study](case-studies/trishul.md) explains the controls and qualifications. A quarantined morphology experiment is implementation/history evidence, not a qualified negative numerical result.

## Potential value and remaining opportunities

A useful internal state could provide a common substrate for forecasting, recognizing changes, uncertainty, and interactive research. A provider-independent laboratory could let that hypothesis be tested without changing brokers or rebuilding execution. Those are potential uses, not demonstrated economic advantages.

The next credible comparison would fix the source information, target, horizon, population, exposure budget, readout capacity, and cost/latency model. It would compare engineered references with learned state on a genuinely appropriate new population. Better likelihood, a plausible scenario plot, or broader historical coverage alone would not resolve the incremental-information question.

## Methodological interpretation

[Proper scoring rules](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) motivate evaluating a forecast distribution rather than only a point guess. They do not convert a density score into utility. Calibration, sharpness, directional accuracy, and economic performance remain separate assessments.

Current work is constrained by dependent/exposed dates, source support and permissions, and incomplete execution qualification. No publication here establishes state-of-the-art prediction, profitable live execution, a full market simulator, or a novel general learning algorithm. Independently developed architecture and targeted empirical findings are the contributions this record supports.
