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

## ADR-0001 · Give each experiment one owner

Superseded by [ADR 0301 · Give one invocation ownership of the experiment and its effects](docs/adr/0301-own-experiment-lifecycle.md), [ADR 0305 · Freeze queue jobs before GPU allocation and measure batch capacity separately](docs/adr/0305-reserve-gpus-and-measure-batches.md), [ADR 0307 · Version the installed commands, examples and manual together](docs/adr/0307-version-the-installed-interface.md).
