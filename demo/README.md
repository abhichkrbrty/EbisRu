# Synthetic causal data pipeline

**Every input is entirely synthetic.** This original example uses invented quotes and trades for `SYNTH` over two declared toy sessions. It contains no historical prices, provider records, strategy rules or fitted model.

From the repository root, using Python 3.10 or newer:

```sh
python3 -B demo/synthetic_pipeline.py
python3 -B -m unittest discover -s demo -p 'test_*.py' -v
```

The first command prints deterministic JSON matching [expected-output.json](expected-output.json). It writes no files and uses no network or external packages.

## Behavior illustrated

1. Normalize two invented event schemas into a typed event contract with UTC timestamps and a deterministic source ID.
2. Reject invalid trades, non-finite numbers, conflicting duplicate IDs and observations outside a declared session. Retain invalid quotes as invalidation events.
3. Partition by explicit session membership; toy sessions are not an exchange calendar implementation.
4. At each decision use the latest quote at or before the decision, reject stale/invalid latest state and retain missing support. A same-time quote is allowed for this example; trade classification may require stricter ordering.
5. Construct a generic log return using only earlier supported decisions in the same session. Reset the rolling state at each session boundary.

Latest invalid quotes are not skipped in favor of older valid prices. Identical duplicate events are counted and collapsed; conflicting IDs fail validation. Future events cannot alter earlier rows. The test suite checks these failure modes and deterministic replay.

This compact in-memory example favors readability. It does not implement the private archive engine, exchange schedules, streaming receipt-time latency or the scale benchmark.

## Probabilistic evaluation contracts

```sh
python3 -B demo/probabilistic_evaluation.py
python3 -B -m unittest discover -s demo -p 'test_*.py' -v
```

This independent example evaluates invented frozen forecast samples using empirical CRPS and Brier scores. It enforces exact session/endpoint identity, rejects late publication and duplicates, preserves unknown outcomes, respects outcome availability, and weights session means equally. Tests include future-suffix mutation and a case where date weighting differs from pooled-row scoring.

All inputs are literal invented values with synthetic session labels. They are not samples, transformations or fits from market data. The reported scores are **demonstration outputs**, not EbisRu or Trishul performance. There is no model training, feature producer, strategy, market acquisition, broker access, uncertainty interval or significance test in this example. The interface cannot prove that an external producer used causal features; that requires separate producer/pipeline validation.

[Scientific context](../docs/case-studies/trishul.md) · [General scoring definitions](../docs/quantitative-research.md).
