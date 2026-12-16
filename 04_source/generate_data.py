# NOCIS - Synthetic Sensor Data Generator

import numpy as np
import pandas as pd


SCENARIOS = [
    "stable",
    "gradual_heating",
    "rapid_heating",
    "fluctuating",
    "heating_cooling"
]


def generate_sensor_data(
    scenario_type,
    duration_seconds=120,
    sensor_noise=1.0,
    sensor_delay=2,
    missing_rate=0.05,
    random_seed=42
):

    rng = np.random.default_rng(random_seed)
    time = np.arange(duration_seconds)

    initial_temp = rng.uniform(22, 32)

    # Generate simulated temperature
    if scenario_type == "stable":
        actual = initial_temp + np.zeros(len(time))

    elif scenario_type == "gradual_heating":
        actual = initial_temp + time * rng.uniform(0.1, 0.25)

    elif scenario_type == "rapid_heating":
        actual = initial_temp + time * rng.uniform(0.3, 0.6)

    elif scenario_type == "fluctuating":
        actual = initial_temp + 12 * (
            1 + np.sin(time / 10)
        )

    elif scenario_type == "heating_cooling":
        midpoint = duration_seconds / 2
        actual = initial_temp + np.minimum(
            time, duration_seconds - time
        ) / midpoint * 30

    else:
        raise ValueError("Unknown scenario type")

    actual = np.clip(actual, 20, 60)

    # Simulate sensor delay
    delay = int(sensor_delay)

    delayed_indices = np.maximum(
        time - delay, 0
    )

    measured = actual[delayed_indices].copy()

    # Add sensor noise
    measured += rng.normal(
        0, sensor_noise, len(time)
    )

    # Simulate missing sensor readings
    missing_mask = rng.random(len(time)) < missing_rate
    measured[missing_mask] = np.nan

    # Reference exposure duration
    exposure = np.zeros(len(time))

    for i in range(len(time)):
        if actual[i] >= 40:
            exposure[i] = (
                exposure[i - 1] + 1 if i > 0 else 1
            )

    # Synthetic reference alert labels
    alert_required = (
        (actual >= 48) |
        ((actual >= 40) & (exposure >= 15))
    )

    data = pd.DataFrame({
        "elapsed_seconds": time,
        "actual_temperature": actual,
        "measured_temperature": measured,
        "exposure_duration": exposure,
        "temperature_rate": pd.Series(measured).diff(),
        "alert_required": alert_required
    })

    return data


if __name__ == "__main__":

    data = generate_sensor_data(
        scenario_type="gradual_heating"
    )

    print("=" * 50)
    print("NOCIS - Sensor Data Generator")
    print("=" * 50)

    print(data.head(10).to_string(index=False))

    print("\nTotal readings:", len(data))

    print(
        "Missing readings:",
        data["measured_temperature"].isna().sum()
    )

    print(
        "Alert-required readings:",
        data["alert_required"].sum()
    )

    print("\nData generation completed.")