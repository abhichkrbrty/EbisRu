# Quantitative research

EbisRu treats dataset construction, model fitting, structural description and economic qualification as separate questions. Research protocols freeze populations, feature contracts, baselines and evaluation rules before the relevant comparison.

## Mathematical feature engineering

Inspected work includes trailing log returns, realized volatility, normalized slopes, velocity/acceleration, observed ranges, session-relative coordinates, cross-instrument context and qualified quote/trade-pressure proxies. These are descriptions of feature families; private formulas, feature combinations and trading thresholds are withheld.

For a generic positive observed price p, a past-only return over lag k is `log(p[t] / p[t-k])`, provided both observations and the required history are supported. A generic quoted spread is `ask[t] - bid[t]`, conditional on a valid fresh quote. The [synthetic demo](../demo/README.md) uses a simple log-return feature solely to explain causal construction.

Missingness, quote age and observation support affect what can be asserted. Tick tests and quote-based pressure estimate trade direction; they do not reveal verified aggressor identity. Displayed quotes do not reveal full depth, hidden liquidity or actual fills.

## Statistical modeling

Completed private research compared KMeans, Gaussian mixture models and Gaussian hidden Markov models, including initialization, occupancy, recurrence, dwell and transition diagnostics. Whole-session sequence boundaries avoid fictitious overnight transitions. Later analysis tested whether a structurally stable state added future-outcome information beyond simple causal baselines.

Other completed comparisons include constants, momentum controls, regularized regression and logistic models. Baselines remain on matched target-specific keys, with undefined metrics and unavailable outputs preserved rather than forced into favorable comparisons.

## Validation design

- Chronological date partitions and training-only preprocessing limit information leakage.
- Purging and horizon support account for overlapping feature/label windows.
- Equal-date weighting prevents activity-heavy sessions from dominating a model.
- Session-level block bootstrap and multiple-comparison controls address dependence and exploratory search.
- Outcome tables remain outside predictor readers; audit checks deny target access during inference.
- Rejection records and losing examples remain part of the evidence.

The program distinguishes historical stability from untouched out-of-sample qualification. Repeatedly inspected dates remain exposed even if assigned a later chronological label. Thousands of rows or contracts sharing a market clock are not thousands of independent trials.

## What was established

Statistical state structure can be stable without useful incremental predictive information. Neural models showed some movement-distribution improvements alongside weak direction and inconsistent benefits from richer inputs. Options models produced mixed results without a reliable economic advantage. The public account reports methodology and these high-level conclusions; market-derived tables and strategy details remain private.

Evidence: E4, E5, E7, E8; [research findings](research-findings.md).
