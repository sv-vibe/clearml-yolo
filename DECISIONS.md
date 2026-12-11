# Architecture decisions

These records describe the installed CY interface at source revision `306f36b4041d9990e3c7ddf0f444c01ef5132939`. For exact command defaults, formats and exceptions, see the [behavior reference](DOCS.md).

- [ADR 0301 · Give one invocation ownership of the experiment and its effects](docs/adr/0301-own-experiment-lifecycle.md)
- [ADR 0302 · Bind each detector to its data, recipe and selected assets](docs/adr/0302-freeze-data-and-model-recipes.md)
- [ADR 0303 · Compare checkpoints on a shared image population with frozen thresholds](docs/adr/0303-compare-on-frozen-populations.md)
- [ADR 0304 · Publish reports and interactive views from recorded evidence](docs/adr/0304-render-from-recorded-evidence.md)
- [ADR 0305 · Freeze queue jobs before GPU allocation and measure batch capacity separately](docs/adr/0305-reserve-gpus-and-measure-batches.md)
- [ADR 0306 · Verify the exported detector against its labelled reference population](docs/adr/0306-verify-serving-export.md)
- [ADR 0307 · Version the installed commands, examples and manual together](docs/adr/0307-version-the-installed-interface.md)

## Superseded records

Earlier entries remain available in Git at this baseline. Their subjects now map to the following records.

## ADR-0300 · Ship the documentation with the installed version

Superseded by [ADR 0307 · Version the installed commands, examples and manual together](docs/adr/0307-version-the-installed-interface.md).

## ADR-0201 · Validate model recipes by field ownership

Superseded by [ADR 0302 · Bind each detector to its data, recipe and selected assets](docs/adr/0302-freeze-data-and-model-recipes.md).

A key that a user can set either changes behavior or is rejected. Keys that accepted only their default (`evaluation.backend`, `evaluation.skip_cohen_kappa`), that CY always overrode (`ultralytics_predict.verbose`) or dropped (`save_dir`), and the calibration key in `cy-compare`, which calibrates nothing, are removed. A saved configuration that still carries one is rejected with a migration message even at the former default: accepting the default silently would keep the key alive in every saved file and let a changed value pass unnoticed. Cohen's kappa stays in every methodology as the constant entry `skip_cohen_kappa: true`, so published payloads keep their shape. The optimizer name is decided by the configuration alone, so CY checks it against its own list before the task exists and a test keeps that list equal to the installed trainer's.

## ADR-0200 · Preserve detector identity from training to deployment

Superseded by [ADR 0302 · Bind each detector to its data, recipe and selected assets](docs/adr/0302-freeze-data-and-model-recipes.md), [ADR 0306 · Verify the exported detector against its labelled reference population](docs/adr/0306-verify-serving-export.md).

## ADR-0110 · Compare checkpoints on a common population

Superseded by [ADR 0303 · Compare checkpoints on a shared image population with frozen thresholds](docs/adr/0303-compare-on-frozen-populations.md), [ADR 0304 · Publish reports and interactive views from recorded evidence](docs/adr/0304-render-from-recorded-evidence.md).

## ADR-0020 · Confine a queue fault to its job and the host binding to the administrator

A worker serves every job of its owner, so a fault in one job's private file (snapshot, progress file, launch record) must not end the worker: the same fault would end it again on every restart and no other job of that owner could run. The worker reports such a job once per cause and keeps going. A pending job whose snapshot or interpreter is unusable fails when it is selected to start. It has no process and no reservation yet, so failing it needs no recovery, and leaving it pending would select it again on every poll. A failure of a shared record (public manifests, ordering, locks, reservations) stays queue-wide: every job depends on those, and continuing could admit two jobs to one GPU.

All users of a host must use one coordination root, and the record that binds the host to it must outlive the locks and recovery evidence it guards. The built-in location is under `/tmp`, which a reboot may clear, so the administrator can name a persistent directory in a system-wide file. A user's own configuration never chooses it: two users choosing differently would bind the host twice. `config` promises validation without effects, so it reads the binding and the directory modes that every other subcommand depends on instead of reporting settings as valid that the next command refuses. A directory the queue did not create keeps its mode. One that only its owner can write is refused with the command that fixes it, since otherwise other users learn of it from a failed write. A directory restricted to a group remains accepted as the administrator's choice.

A cancelled job's record must say that it was cancelled, whenever the cancel arrived. A job cancelled before its command ran says so, and the guardian checks for a cancel under the same lock that `cancel` writes under, so a cancel landing just before the job becomes running is not recorded as a guardian failure. A repeated cancel changes nothing and therefore writes nothing: a revision bump would invalidate a reordering another user prepared. A committed reordering or archive change that has to be shown with recorded values carries a flag in the returned view, because an interface that owns the terminal cannot show a log line.

## ADR-0001 · Give each experiment one owner

Superseded by [ADR 0301 · Give one invocation ownership of the experiment and its effects](docs/adr/0301-own-experiment-lifecycle.md), [ADR 0305 · Freeze queue jobs before GPU allocation and measure batch capacity separately](docs/adr/0305-reserve-gpus-and-measure-batches.md), [ADR 0307 · Version the installed commands, examples and manual together](docs/adr/0307-version-the-installed-interface.md).
