# Freeze queue jobs before GPU allocation and measure batch capacity separately

A sweep can be submitted before suitable GPUs are available. cy-queue validates all concrete settings at admission, persists one snapshot per job, then binds the actual devices to that snapshot while preserving explicitly CPU-bound phases. The CY package exposes scheduling interfaces and the separate queue package owns host coordination, job records, workers, terminal UI and GPU holds. Host binding, reservations and atomic job updates let multiple users inspect or recover jobs without replacing another worker’s claim.

Batch estimation tests model and resolution profiles on available GPUs and distinguishes validated capacity from ceilings, numerical limits and failure. The evidence ledger describes the trials. Training with an automatic batch reads the separate capacity table, taking account of the weakest participating GPU. An experiment thus consumes an explicit capacity choice and never retries training with altered settings.

[Queue commands and recovery](../queue/README.md) · [Queue state and reservations](../queue/state.md) · [Batch probing](../commands/cy-batch-estimate.md) · [Training lookup table](../formats/batch-table.md)
