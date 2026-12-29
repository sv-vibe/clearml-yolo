"""Keep Ultralytics from sending usage events, without changing the user's settings file."""


def disable_usage_events() -> None:
    """Switch off the event sender of this process.

    ``YOLO_OFFLINE`` would do the same, but it also stops download retries and optional fonts.
    The ``sync`` setting is not an option either: assigning it writes the user's settings file.
    """
    from ultralytics.utils.events import events

    events.enabled = False
