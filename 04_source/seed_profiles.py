# NOCIS - Neural Simulation Profiles

from database import get_connection
from psycopg.types.json import Jsonb


profiles = [
    (
        "Normal Sensory Model",
        "TRPV1-inspired",
        True,
        0.5,
        {
            "stimulus_type": "thermal",
            "activation_gain": 1.0,
            "model_type": "simplified",
            "parameter_unit": "normalized"
        },
        "https://www.nobelprize.org/prizes/medicine/2021/advanced-information/",
        "Simplified functional thermal sensory neuron model."
    ),
    (
        "CIPA-like Model",
        "Absent nociceptive pathway",
        False,
        None,
        {
            "stimulus_type": "thermal",
            "activation_gain": 0.0,
            "model_type": "simplified",
            "parameter_unit": "normalized"
        },
        "https://www.ncbi.nlm.nih.gov/books/NBK1769/",
        "Simplified representation of absent nociceptive activity."
    ),
    (
        "Optogenetic Model",
        "ChR2-inspired",
        True,
        0.5,
        {
            "stimulus_type": "optical",
            "activation_gain": 1.0,
            "model_type": "simplified",
            "parameter_unit": "normalized"
        },
        "https://doi.org/10.1038/nn1525",
        "Hypothetical functional light-sensitive neuron model."
    )
]


def seed_profiles():
    with get_connection() as connection:
        with connection.cursor() as cursor:

            for profile in profiles:

                cursor.execute("""
                    SELECT source_id
                    FROM research_sources
                    WHERE source_url = %s;
                """, (profile[5],))

                source = cursor.fetchone()

                if source is None:
                    raise ValueError(
                        f"Source not found: {profile[5]}"
                    )

                cursor.execute("""
                    INSERT INTO neuron_profiles (
                        profile_name,
                        channel_type,
                        is_functional,
                        activation_threshold,
                        model_parameters,
                        source_id,
                        description
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT (profile_name) DO NOTHING;
                """, (
                    profile[0],
                    profile[1],
                    profile[2],
                    profile[3],
                    Jsonb(profile[4]),
                    source[0],
                    profile[6]
                ))

            cursor.execute("""
                SELECT neuron_id, profile_name, is_functional
                FROM neuron_profiles
                ORDER BY neuron_id;
            """)

            records = cursor.fetchall()

            print("=" * 50)
            print("NOCIS - Neural Simulation Profiles")
            print("=" * 50)

            for record in records:
                status = "Functional" if record[2] else "Absent"

                print(
                    f"[{record[0]}] {record[1]} - {status}"
                )

            print("=" * 50)
            print(f"Total profiles: {len(records)}")


if __name__ == "__main__":
    seed_profiles()
    