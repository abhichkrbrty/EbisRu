# Architecture

EbisRu separates provider access, causal state, research, inference and execution through explicit contracts. The diagram summarizes inspected components across several research stages; it does not imply a continuously deployed end-to-end service.

```mermaid
flowchart TB
    subgraph Inputs[Private input boundary]
        REST[Historical REST adapters]
        Archive[DigitalOcean Spaces archives]
        Stream[WebSocket adapter: inactive]
    end
    subgraph Data[Implemented data engineering]
        Normalize[Schema and event normalization]
        Qualify[Integrity, ordering and source qualification]
        Commit[Atomic per-session completion]
        Features[Causal state and feature Parquet]
        Outcomes[Separate outcome Parquet]
    end
    REST --> Normalize
    Archive --> Qualify
    Stream -. not activated .-> Normalize
    Normalize --> Qualify --> Commit
    Commit --> Features
    Commit --> Outcomes
    subgraph Research[Completed local research]
        Split[Chronological partitions]
        Fit[Training-only transforms and model fitting]
        Eval[Matched evaluation and rejection records]
    end
    Features --> Split --> Fit --> Eval
    Outcomes --> Fit
    Outcomes --> Eval
    Fit --> Model[Private model artifacts]
    Features --> Inference[Feature-only inference]
    Model --> Inference
    Inference -. reviewed interface .-> Risk[Risk and execution abstractions]
    Risk -. local replay only .-> Virtual[Durable virtual shadow runtime]
```

## Contract boundaries

| Boundary | Engineering responsibility | Status |
|:---|:---|:---|
| Market data port | Provider-neutral canonical bars; provider adapters own normalization | Source and tests inspected |
| Event adapter | Source timestamps, sequence identity, conditions and distinct receipt timing | Historical conversion completed; streaming activation unverified |
| Session partition | Exact calendar grid, versioned schema, file hashes and completion identity | Implemented; restart and corruption cases documented |
| Feature/outcome split | Past-only predictors; physically separate future labels and support diagnostics | Implemented and validated |
| Forecast | Schema, session, input-time and training-cutoff validation | Implemented; independent inference validated |
| Risk/execution port | Intent, account, position, order and reconciliation abstractions | PAPER foundation inspected; no production claim |
| Virtual shadow | Non-broker sink, journaled state and deterministic recorded replay | Locally validated; inactive |

## Reliability and time semantics

Session boundaries are first-class: rolling state does not silently cross sessions, early closes are explicit and missing observations retain support masks. Historical SIP timestamps reconstruct an information clock; they do not establish actual live receipt latency.

The session pipeline stages output, validates dependencies and file identities, then makes the completed partition visible atomically. Matching requests can skip verified completion; incompatible requests and corrupt completion fail. The virtual shadow uses a durable SQLite journal with transactionally consistent state and configuration-pinned decision identities.

## Planned operational work

Authenticated streaming qualification, sustained reconnect/storage tests, operational monitoring and broker lifecycle reconciliation need separate work. Model promotion also needs a reserved evaluation population. These are planned gates, not completed deployments.

Evidence: E1–E6, E9 in the [evidence map](evidence.md).
