# NOCIS - Scientific Research Sources

from database import get_connection


sources = [
    (
        "NTRK1 Congenital Insensitivity to Pain with Anhidrosis",
        None,
        2020,
        "Scientific Reference",
        "https://www.ncbi.nlm.nih.gov/books/NBK1769/",
        "CIPA and the loss of protective sensory functions."
    ),
    (
        "The Nobel Prize in Physiology or Medicine 2021",
        "David Julius, Ardem Patapoutian",
        2021,
        "Scientific Background",
        "https://www.nobelprize.org/prizes/medicine/2021/advanced-information/",
        "Thermal and mechanical sensory transduction."
    ),
    (
        "The Nobel Prize in Physiology or Medicine 2026 - Optogenetics",
        "Karolinska Institutet",
        2026,
        "Official Nobel Announcement",
        "https://news.ki.se/the-nobel-prize-to-the-pioneers-of-optogenetics-peter-hegemann-georg-nagel-and-karl-deisseroth",
        "Light-gated ion channels and optogenetic control of neural activity. Primary inspiration for NOCIS."
    ),
    (
        "Millisecond-timescale, genetically targeted optical control of neural activity",
        "Edward S Boyden, Feng Zhang, Ernst Bamberg, Georg Nagel, Karl Deisseroth",
        2005,
        "Research Article",
        "https://doi.org/10.1038/nn1525",
        "Foundational research on channelrhodopsin-2 and optical control of neurons."
    )
]


def seed_sources():
    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.executemany("""
                INSERT INTO research_sources (
                    title,
                    authors,
                    publication_year,
                    source_type,
                    source_url,
                    description
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (source_url) DO NOTHING;
            """, sources)

            cursor.execute("""
                SELECT source_id, title
                FROM research_sources
                ORDER BY source_id;
            """)

            records = cursor.fetchall()

            print("=" * 50)
            print("NOCIS - Scientific Research Sources")
            print("=" * 50)

            for record in records:
                print(f"[{record[0]}] {record[1]}")

            print("=" * 50)
            print(f"Total sources: {len(records)}")


if __name__ == "__main__":
    seed_sources()