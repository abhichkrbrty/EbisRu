# Technology stack

Tools below are tied to inspected source, package metadata or completed research reports. A declared optional dependency alone is not counted as an accomplishment.

| Layer | Inspected technologies | Use and evidence |
|:---|:---|:---|
| Core | Python, typing protocols, dataclasses | Provider-independent data and execution contracts |
| Numerical data | NumPy, pandas | Typed event arrays, time-series transforms and evaluation |
| Storage | Apache Arrow / Parquet, gzip, compressed NumPy | Batched columnar partitions and private compact caches |
| Cloud archives | DigitalOcean Spaces, S3-compatible HTTPS / request signing | Completed bounded object recovery; actual payload integrity checks |
| Historical integration | Massive REST, Alpaca historical-data SDK | Historical provider adapters and normalization |
| Streaming integration | Alpaca SIP WebSocket, Python websockets | Inactive shadow adapter; recorded decoder/replay evidence |
| Statistical modeling | scikit-learn, hmmlearn; numerical ridge/logistic solvers | Completed clustering, mixture, HMM and regularized-model experiments |
| Deep learning | PyTorch | Completed causal convolutional and earlier recurrent/MLP experiments |
| Calendars | exchange-calendars, timezone-aware timestamps | Session grids, early closes and boundary validation |
| Reliability | SHA-256, atomic filesystem operations, SQLite WAL | Integrity, completed-partition identity and durable virtual state |
| Validation | pytest, independent reconstruction and replay checks | Private test source plus saved validation reports |
| Public demonstration | Python standard library, unittest | Entirely synthetic, network-free examples |
| Documentation | Markdown, Mermaid | Public architecture and engineering case studies |

## Status boundaries

Historical processing and model research have completed run evidence. WebSocket transport is implemented but inactive. The main execution adapter is constrained to PAPER in inspected source/tests; the isolated virtual runtime has no broker order sink. Neither establishes a production deployment.

Optional packages and future integrations are deliberately omitted unless inspected evidence shows their use. The public demo does not require the private stack, credentials, a market-data subscription or model files.

Evidence: E1–E9 in the [evidence map](evidence.md).
