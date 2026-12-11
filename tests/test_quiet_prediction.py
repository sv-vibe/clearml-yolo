"""Prediction output belongs to CY: the group has no verbosity key and inference runs quiet."""

from clearml_yolo.adapters.yolo.config import prediction_defaults
from clearml_yolo.adapters.yolo.inference import _prediction_configuration


def test_prediction_defaults_have_no_verbosity_key() -> None:
    assert "verbose" not in prediction_defaults()
    assert "verbose" not in prediction_defaults(inherit=False)


def test_inference_always_turns_the_native_log_off() -> None:
    settings = _prediction_configuration("weights.pt", prediction_defaults(inherit=False))
    assert settings["verbose"] is False
