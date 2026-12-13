# Give one invocation ownership of the experiment and its effects

The pipeline and the individual experiment commands need to produce replayable results even when a worker dies or a publication stalls. Hydra composes the command, validates settings before launch and on Agent replay, and passes a per-invocation set of typed ports to the use cases. One owner holds the task, run directory, output model, logs and final status while workers and distributed ranks return results to it.

Contain writes beneath CY_HOME and retain process identity by PID and start time for cancellation. Local stdout, stderr, scalar and progress records survive failures. The full pipeline journals later stage failures after a usable training checkpoint, while standalone commands retain their strict exit behavior. Output Model publication uses SDK upload completion, task flush acknowledgement, owner association and a metadata readback containing the local checkpoint digest. A consumer validates checkpoint bytes when downloading the model. An uncertain delivery is recorded and an unconfirmed close prevents reuse in the process. This avoids launching a duplicate publication to repair an ambiguous acknowledgement.

The controller hashes scientific inputs independently of the executable replay configuration. Cache policy version 2 omits host-local asset paths from parsed model asset records and keeps their identity fields. Opaque asset documents remain byte-sensitive. This change invalidates prior controller cache entries once.

The replay adapter reads the task snapshot once. Remote Ultralytics training interprets a missing native group as the historical format and recovers only `device`, `data` and `exist_ok` from General. An explicitly empty native group already belongs to the current format. The adapter detaches configuration values before handling overrides and redacts only the published copy.

[Pipeline and skip behavior](../commands/cy.md) · [Publication and replay](../publication.md) · [Workspace and diagnostics](../workspace.md)
