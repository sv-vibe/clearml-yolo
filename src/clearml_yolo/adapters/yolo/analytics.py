"""Keep Ultralytics from contacting its vendor, without changing the user's settings file."""


def disable_vendor_requests() -> None:
    """Switch off the event sender and the update check of this process.

    ``Model.train`` asks PyPI for a newer release before it builds the trainer, so call this first.
    ``YOLO_OFFLINE`` would do the same, but it also stops download retries and optional fonts.
    The ``sync`` setting is not an option either: assigning it writes the user's settings file.
    """
    from ultralytics.utils import checks
    from ultralytics.utils.events import events

    events.enabled = False
    checks.check_pip_update_available = lambda: False
