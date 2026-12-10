# Trishul — investigating artificial market understanding

**A research program within EbisRu: observation → internal state → possible futures → independent assessment.**

I began Trishul with a question broader than the next price movement: could a system develop a useful internal representation of a market by observing how it changes? Such a representation would need to retain relevant history, distinguish developing situations, anticipate several possible outcomes, and revise expectations as new evidence arrives.

“Understanding” names the research objective. The experiments examine measurable properties—representation, retention, predictive increment, calibration, and timing—rather than treating the word as a demonstrated cognitive capability.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="../assets/trishul-findings-compact-dark.svg">
  <source media="(max-width: 640px)" srcset="../assets/trishul-findings-compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/trishul-findings-dark.svg">
  <img alt="Experimental findings separate internal state, memory retention, future uncertainty and useful prediction" src="../assets/trishul-findings-light.svg">
</picture>

*The results separate abilities that are often conflated. The visual summarizes reported decisions; it does not encode numerical scores or a market path.*

## Why a fixed feature vector was not the whole question

Engineered features make a hypothesis explicit. They also decide in advance which aspects of history the learner receives. The alternative I investigated was a persistent learned state: each observation changes an internal representation that can preserve information not present in the current snapshot alone.

That idea has precedents in recurrent models and world-model research. Trishul's particular question is whether such state adds useful information about a partially observed market beyond strong observable-state references. The relevant challenge is not simply compression; it is learning what remains informative before a development becomes obvious.

## From repeated observation to machine concept discovery

The perception question grew from repeated inspection of developing price structure: could a machine acquire useful concepts through experience rather than receive only a predefined indicator or formation vocabulary? That motivated comparisons among numerical sequences, visual representations, geometry, and learning objectives.

A rendered chart does not add information to the source observations it depicts. It can change the inductive bias, normalization, or learning difficulty. The research therefore needs matched-information controls before an image-based result can be attributed to a better market concept. Recognizing a completed shape is also different from distinguishing an emerging development early enough to matter.

The learned-state implementations still receive selected causal observation channels and explicit support masks. They do not remove feature design or provide an assumption-free view of a market. The distinction being tested is how history is represented and used beyond a current snapshot, not whether the model has escaped all human representation choices.

## What I built and investigated

The program progressed through statistical expectation/residual models, recurrent multichannel prediction, latent trajectory analysis, conditional scenarios, native path learners, and history-access/retention interventions. Separate perception studies examined whether encoding and learning objectives could explain earlier failures.

The sequence learner updates a recurrent state and emits distributions at several horizons. Later native work uses a separate autoregressive future-path decoder. Memory probes and resets expose what the state retains; strong readouts and matched controls test whether it adds future information. Formation and scenario studies ask whether developing paths can be distinguished from plausible alternatives rather than merely named after completion.

## The central result: memory and anticipation can diverge

The models represented persistent structure and accessible history. A later retention intervention improved historical reconstruction relative to its prediction-trained reference, while a stronger engineered context reference remained better on the declared history targets and the tested future-prediction combination did not advance. That experiment made the distinction tangible: preserving more of the past is a different achievement from identifying what matters for the future.

Earlier statistical gains also weakened when stronger current-state, activity, volatility, and clock controls were introduced. Recurrent trajectories and scenario outputs could be informative descriptions without meeting the primary predictive advancement criteria. Negative findings narrowed specific hypotheses; they did not prove an information-theoretic market limit.

## Research context and next questions

[World Models](https://arxiv.org/abs/1803.10122), [PlaNet](https://arxiv.org/abs/1811.04551), and [Dreamer](https://arxiv.org/abs/2301.04104) provide context for learning internal dynamics and possible futures. Their control environments include action and reward mechanisms that this observational market program has not qualified. Architecture-level resemblance is not benchmark equivalence.

The open question is which combination of observations, representations, objectives, and timing could yield useful incremental information. More memory, finer data, or a more expressive decoder each needs its own controlled test. A stronger case would require matched source support, a fixed independent readout, an appropriately new confirming population, and realistic execution constraints.

[Read the models and experiments](case-studies/trishul.md) · [Compare with related research](research-context.md#trishul-and-world-model-research) · [Quantitative methodology](quantitative-research.md)

## Current limits

The work supports learned state and history, not qualified directional alpha, profitable execution, human-like comprehension, or a validated market simulator. Chronological evaluation dates were partly historically exposed; source rights and dependent samples constrain further work and public reproduction. The public account retains qualitative findings and general mathematics; restricted plots, fitted artifacts, feature recipes, and numerical market-derived score tables are excluded.
