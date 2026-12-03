# Options intelligence

The options work separates an option's causal observed state from future outcomes and makes underlying-model forecasts optional. This permits independent options modeling without requiring a movement model to be available or scientifically qualified.

## Implemented foundation

- Contract identity, expiry and multiplier validation.
- Backward quote alignment, freshness checks and explicit invalidation.
- Premium, spread and historical quote-context features with missingness preserved.
- Separate future midpoint and quote-side economic diagnostics.
- Versioned feature-only consumers and independently reloadable model artifacts.
- Causal contract ranking with deterministic ties, retained unknown outcomes and abstention behavior.

The latest reviewed options experiment completed fixed ridge/logistic model fitting, train-only transforms, date-balanced masked targets and independent inference validation. A neural options model remains planned; it is not a completed capability.

## Market microstructure and economics

Research distinguishes a supported endpoint from a complete sampled path and from an executable continuous path. Quote-side valuations incorporate spreads and modeled transaction costs; they do not prove fills or an account's achieved return. Contract rows at the same timestamp share market movement and are not independent samples.

Options contract selection adds expiry, premium, spread, affordability and source-support dimensions. The public portfolio describes these abstractions without publishing selection rules, fitted coefficients, private cost configurations or licensed examples.

## Findings and limitations

The completed statistical comparison found mixed predictive evidence and no sufficiently reliable economic or contract-selection advantage. Missing option trade histories, historical IV/Greeks, uneven selected panels and incompatible underlying forecast coverage remain explicit limitations. No Greeks, trades or synchronized out-of-training forecasts were fabricated.

Operational options execution and neural options training require separate future qualification. This portfolio includes no live option service, broker access, contract recommendation or profitability claim.

Evidence: E5 and E7 in the [evidence map](evidence.md).
