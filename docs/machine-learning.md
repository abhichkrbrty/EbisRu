# Machine learning

I investigated neural models to ask whether temporal context and richer observations could contribute beyond simpler causal references. The first completed temporal-network comparison studied several input groups under a common training/evaluation boundary. Later Trishul work shifted toward persistent internal state, historical information, and conditional future paths.

The implementation includes completed local training, retained model artifacts, and feature-only inference. Those are the means to examine a hypothesis; model complexity is not the accomplishment by itself. The studies found mixed distributional improvements, weak direction, and no consistently better result from simply adding richer inputs.

The [Trishul research identity](trishul.md) explains the broader artificial-market-understanding objective. [Related research](research-context.md) places the work beside established financial representation learning and probabilistic forecasting without a matched benchmark or superiority claim.

## Neural architecture

The completed movement-model comparison uses a compact causal temporal convolutional network. Group-specific input adapters feed a shared residual dilated-convolution encoder and multiple output heads. Earlier controlled work also implemented recurrent, multilayer-perceptron and event-oriented alternatives.

```mermaid
flowchart TB
    F[Causal session frames] --> P[Frozen training-only transforms]
    P --> A[Feature-group adapters]
    A --> T[Causal residual temporal encoder]
    T --> H[Multiple forecast heads]
    H --> O[Versioned forecast and support]
    Y[Separate supported targets] -. training only .-> L[Masked losses]
    H -. training only .-> L
```

The temporal blocks use left padding and per-position channel normalization. A future-position perturbation test verifies that earlier representations remain unchanged. The actual input sequence length bounds available history; a larger theoretical receptive field does not create additional observations.

## Training infrastructure

- Completed fresh-weight training for four fixed feature-group configurations.
- Train-only numeric transforms and categorical vocabularies, with explicit unknown/missing handling.
- Equal-date target weights and target-specific support masks.
- Sanitized missing labels with zero fitting weight, checked for unintended gradients.
- Development-only stopping and checkpoint selection; saved epoch, optimizer and random-state records.
- CPU runtime measurement and bounded batches assembled from shared session caches.

The reviewed movement experiment used 60 dates in a chronological 42/9/9 split. All dates were historically exposed; the final segment is an engineering stability check. Multiple-seed repetition and pretrained transfer were not executed in that experiment. Model weights, fitted preprocessing, target definitions and private training code are excluded from this portfolio.

## Inference infrastructure

Independent inference loads private model artifacts and feature frames without reading outcomes or importing historical replay. Validation covers single/batch/incremental parity, serialization, schema enforcement, unsupported inputs, session horizons and training-cutoff rejection. A separately audited consumer denies outcome-file access.

## Findings and deployment status

The completed neural comparison reported mixed or inconclusive scientific evidence. Some movement-distribution errors improved relative to matched linear baselines; endpoint and direction results did not establish dependable trading intelligence. More features did not consistently improve results.

This is trained-and-tested research software. Production serving, live feed parity, operational deployment and trading qualification are not established. No training or private inference was run while preparing this portfolio.

Evidence: E4 and E8 in the [evidence map](evidence.md).

## Later observational-model research

The [Trishul case study](case-studies/trishul.md) extends this earlier temporal-network snapshot with completed recurrent/native observation models, latent-history probes, reset/access interventions and probabilistic path evaluation. The earlier TCN experiment and later recurrent/native experiments are separate architectures and populations.

Nontrivial state/history learning did not establish qualified directional alpha or economic value against strong controls. Some later proposed fitting was source-rights blocked; frozen-output diagnostics must not be described as a newly trained model. Current qualitative scientific decisions and evidence limits are documented in the case study and E11.
