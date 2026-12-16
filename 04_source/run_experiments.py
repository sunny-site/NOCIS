# NOCIS - Experiment Execution Engine

import pandas as pd
import numpy as np

from database import get_connection
from generate_data import generate_sensor_data, SCENARIOS
from simulation import simulate_neural_response
from psycopg.rows import dict_row


REPETITIONS = 20
DURATION = 120
BASE_SEED = 42


def nullable_float(value):
    return None if pd.isna(value) else float(value)


def run_experiments():

    rng = np.random.default_rng(BASE_SEED)

    experiment_count = 0
    reading_count = 0
    response_count = 0

    with get_connection() as connection:
        with connection.cursor(row_factory=dict_row) as cursor:

            cursor.execute("""
                SELECT *
                FROM neuron_profiles
                ORDER BY neuron_id;
            """)

            profiles = cursor.fetchall()

            if len(profiles) != 3:
                raise ValueError("Three neuron profiles required.")

            cursor.execute("""
                SELECT COUNT(*) AS total
                FROM experiments;
            """)

            if cursor.fetchone()["total"] > 0:
                print("Experiments already exist.")
                print("Duplicate data generation prevented.")
                return

            print("=" * 55)
            print("NOCIS - Experiment Execution Engine")
            print("=" * 55)

            for scenario in SCENARIOS:

                for repetition in range(REPETITIONS):

                    seed = int(rng.integers(1, 1000000))
                    noise = round(float(rng.uniform(0, 3)), 2)
                    delay = int(rng.integers(0, 6))
                    missing_rate = float(rng.uniform(0, 0.15))

                    data = generate_sensor_data(
                        scenario_type=scenario,
                        duration_seconds=DURATION,
                        sensor_noise=noise,
                        sensor_delay=delay,
                        missing_rate=missing_rate,
                        random_seed=seed
                    )

                    for profile in profiles:

                        experiment_name = (
                            f"{profile['profile_name']} - "
                            f"{scenario} - {repetition + 1}"
                        )

                        cursor.execute("""
                            INSERT INTO experiments (
                                neuron_id,
                                experiment_name,
                                scenario_type,
                                duration_seconds,
                                sensor_noise,
                                sensor_delay,
                                random_seed,
                                description
                            )
                            VALUES (%s, %s, %s, %s,
                                    %s, %s, %s, %s)
                            RETURNING experiment_id;
                        """, (
                            profile["neuron_id"],
                            experiment_name,
                            scenario,
                            DURATION,
                            noise,
                            delay,
                            seed,
                            f"Synthetic experiment; "
                            f"missing_rate={missing_rate:.6f}"
                        ))

                        experiment_id = cursor.fetchone()[
                            "experiment_id"
                        ]

                        experiment_count += 1

                        for row in data.itertuples(index=False):

                            cursor.execute("""
                                INSERT INTO sensor_readings (
                                    experiment_id,
                                    elapsed_seconds,
                                    actual_temperature,
                                    measured_temperature,
                                    exposure_duration,
                                    temperature_rate,
                                    alert_required
                                )
                                VALUES (%s, %s, %s, %s,
                                        %s, %s, %s)
                                RETURNING reading_id;
                            """, (
                                experiment_id,
                                float(row.elapsed_seconds),
                                float(row.actual_temperature),
                                nullable_float(
                                    row.measured_temperature
                                ),
                                float(row.exposure_duration),
                                nullable_float(
                                    row.temperature_rate
                                ),
                                bool(row.alert_required)
                            ))

                            reading_id = cursor.fetchone()[
                                "reading_id"
                            ]

                            reading_count += 1

                            # Illustrative optical stimulation
                            # controlled by observable sensor data
                            light_intensity = 0.0

                            if not pd.isna(
                                row.measured_temperature
                            ):
                                if row.measured_temperature >= 42:
                                    light_intensity = 0.8

                            response = simulate_neural_response(
                                temperature=float(
                                    row.actual_temperature
                                ),
                                profile=profile,
                                light_intensity=light_intensity
                            )

                            cursor.execute("""
                                INSERT INTO neural_responses (
                                    reading_id,
                                    stimulus_intensity,
                                    channel_activation,
                                    membrane_potential,
                                    action_potential,
                                    response_delay
                                )
                                VALUES (%s, %s, %s,
                                        %s, %s, %s);
                            """, (
                                reading_id,
                                response["stimulus_intensity"],
                                response["channel_activation"],
                                response["membrane_potential"],
                                bool(response["action_potential"]),
                                response["response_delay"]
                            ))

                            response_count += 1

                print(f"Completed scenario: {scenario}")

    print("=" * 55)
    print("NOCIS - Experiments Completed")
    print("=" * 55)
    print("Total experiments:", experiment_count)
    print("Total sensor readings:", reading_count)
    print("Total neural responses:", response_count)
    print("Database insertion: SUCCESSFUL")


if __name__ == "__main__":
    run_experiments()