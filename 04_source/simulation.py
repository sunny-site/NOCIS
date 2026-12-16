# NOCIS - Neural Simulation Engine
# Simplified computational sensory model

import numpy as np


def normalize_temperature(temperature):
    """
    Convert simulated temperature to a normalized
    stimulus intensity between 0 and 1.
    """

    intensity = (temperature - 20.0) / 40.0

    return float(np.clip(intensity, 0.0, 1.0))


def sigmoid_activation(intensity, threshold=0.5, slope=12.0):
    """
    Calculate simplified channel activation.
    """

    activation = 1.0 / (
        1.0 + np.exp(-slope * (intensity - threshold))
    )

    return float(activation)


def simulate_neural_response(
    temperature,
    profile,
    light_intensity=0.0
):
    """
    Simulate a neural response based on a neuron profile.
    """

    thermal_intensity = normalize_temperature(temperature)

    parameters = profile["model_parameters"]

    stimulus_type = parameters.get(
        "stimulus_type", "thermal"
    )

    activation_gain = parameters.get(
        "activation_gain", 1.0
    )

    if stimulus_type == "optical":
        stimulus = float(
            np.clip(light_intensity, 0.0, 1.0)
        )
    else:
        stimulus = thermal_intensity

    # Absent or non-functional neural pathway
    if not profile["is_functional"]:
        return {
            "stimulus_intensity": stimulus,
            "channel_activation": 0.0,
            "membrane_potential": None,
            "action_potential": False,
            "response_delay": None
        }

    threshold = profile["activation_threshold"]

    activation = sigmoid_activation(
        stimulus,
        threshold
    )

    activation = float(
        np.clip(activation * activation_gain, 0.0, 1.0)
    )

    # Illustrative membrane potential approximation
    membrane_potential = -70.0 + (40.0 * activation)

    # Simplified firing condition, not a biological AP model
    action_potential = membrane_potential >= -55.0

    return {
        "stimulus_intensity": stimulus,
        "channel_activation": activation,
        "membrane_potential": membrane_potential,
        "action_potential": action_potential,
        "response_delay": None
    }