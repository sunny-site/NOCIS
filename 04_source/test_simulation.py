# NOCIS - Neural Simulation Test

from database import get_connection
from simulation import simulate_neural_response
from psycopg.rows import dict_row


with get_connection() as connection:
    with connection.cursor(row_factory=dict_row) as cursor:

        cursor.execute("""
            SELECT *
            FROM neuron_profiles
            ORDER BY neuron_id;
        """)

        profiles = cursor.fetchall()


print("=" * 55)
print("NOCIS - Neural Simulation Test")
print("=" * 55)

for profile in profiles:

    response = simulate_neural_response(
        temperature=45.0,
        profile=profile,
        light_intensity=0.8
    )

    print("\nProfile:", profile["profile_name"])

    print(
        "Stimulus intensity:",
        round(response["stimulus_intensity"], 4)
    )

    print(
        "Channel activation:",
        round(response["channel_activation"], 4)
    )

    print(
        "Membrane potential:",
        response["membrane_potential"]
    )

    print(
        "Action potential:",
        response["action_potential"]
    )

print("\n" + "=" * 55)
print("Simulation test completed.")