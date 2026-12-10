# Trading infrastructure and research-to-execution boundaries

[Quantitative research](quantitative-research.md) · [Architecture](architecture.md) · [Evidence](evidence.md)

The inspected EbisRu implementation separates data, research, signal decisions, risk and execution. The public portfolio does not distribute strategy logic or imply that a successful replay is live trading.

```mermaid
flowchart TB
    D[Provider-independent market-data ports] --> C[Canonical data and causal features]
    C --> R[Research / backtest / experiment registry]
    R --> A[Explicit acceptance and execution boundary]
    A --> K[Risk checks and session / account state]
    K --> J[Intent identity and append-only journal]
    J --> P[PAPER-constrained broker adapter]
    P --> Q[Orders / positions / reconciliation]
    Q --> K
    C --> V[Separate virtual shadow runtime]
    V --> W[Recorded replay and durable virtual state]
    V -. inactive .-> S[Authenticated streaming]
    X[Live-money execution: not supported / not qualified]
```

The diagram describes separate source paths. It does not claim that every research model was accepted into execution or that the virtual runtime submits PAPER orders.

## Provider and execution contracts

`MarketDataPort` abstracts historical bar requests. `ExecutionPort` abstracts account, positions, orders, client-order lookup, submission, cancellation and market clock. Provider adapters normalize external types behind those contracts.

The inspected Alpaca adapter is constrained to PAPER and rejects a non-paper endpoint. The default research mode does not imply a broker connection. No current authenticated broker session or operational paper deployment was established during this audit.

## Risk and lifecycle engineering

The source includes risk configuration/context/decisions, a kill switch, market-session checks, order planning, stable client-order identity, duplicate-intent detection, journal records and reconciliation. Tests cover the PAPER adapter, risk behavior and paper loop. Exact limits and strategy-specific entry/exit logic are excluded.

A deterministic client order ID and a local journal reduce duplicate intent but do not create exactly-once external execution under every network failure. Reconciliation must inspect broker state after ambiguous submission rather than blindly resend. Positions and outstanding orders are state, not values inferred from a backtest chart.

## Research and reproducibility

The filesystem experiment registry records configurations and artifacts for research runs. Later research uses frozen protocols, source hashes, prediction seals, exposure manifests and per-date comparisons. Backtest/evaluation code exists privately, but the public synthetic demo is not a reproduction of a complete historical strategy tournament.

Causal replay preserves session ordering, availability, support and state transitions. Future outcomes are isolated from predictor readers. A recorded replay can qualify deterministic software behavior without qualifying prospective data arrival, live fill economics or an investment strategy.

## Virtual shadow runtime

An isolated shadow implementation has recorded decoder/replay and durable virtual-state evidence. Its WebSocket transport is implemented but authenticated streaming remained inactive in the inspected record. The virtual runtime has no broker order sink. It is distinct from both historical research and the main PAPER adapter.

## Status matrix

| Capability | Verified scope |
| --- | --- |
| Historical provider adapters | Implemented and used in bounded research/data workflows |
| Backtest/replay and experiment records | Source and completed local research evidence inspected |
| Risk, positions, order contracts and reconciliation | Source and relevant tests inspected |
| PAPER execution adapter | Constrained implementation and test evidence; current operational deployment not established |
| Virtual shadow execution | Recorded local replay; no broker order sink |
| Authenticated live streaming | Implemented adapter, inactive / unqualified operational path |
| Live-money trading / profitable execution | Not supported or established by this portfolio |

Further qualification would require authorized source access, realistic latency/cost/fill assumptions, failure/restart reconciliation, risk enforcement and genuinely prospective observation. No such future result is claimed here.
