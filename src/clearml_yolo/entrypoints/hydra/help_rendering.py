"""Render command help without Hydra's unused configuration-group listing."""

from argparse import ArgumentParser
from collections.abc import Generator
from contextlib import contextmanager

from hydra._internal.hydra import Hydra  # noqa: PLC2701 - Hydra has no public help hook
from hydra._internal.utils import get_args_parser  # noqa: PLC2701 - the parser hydra.main uses
from omegaconf import DictConfig

_GROUP_PLACEHOLDER = "CONFIG_GROUPS"


@contextmanager
def fast_command_help() -> Generator[None, None, None]:
    """Skip the listing during ``--help`` when the help template does not print it.

    Hydra lists every registered group before it fills the template, which takes most of
    the time of a help request. A user's template that names the listing still receives it.
    """
    if not get_args_parser().parse_args().help:
        yield
        return
    native_help = Hydra.get_help
    native_listing = Hydra.format_config_groups

    def get_help(self: Hydra, help_cfg: DictConfig, cfg: DictConfig, args_parser: ArgumentParser, resolve: bool) -> str:
        if _GROUP_PLACEHOLDER not in help_cfg.template:
            Hydra.format_config_groups = lambda *_args, **_options: ""  # type: ignore[method-assign]
        return native_help(self, help_cfg, cfg, args_parser, resolve)

    Hydra.get_help = get_help  # type: ignore[method-assign]
    try:
        yield
    finally:
        Hydra.get_help = native_help  # type: ignore[method-assign]
        Hydra.format_config_groups = native_listing  # type: ignore[method-assign]
