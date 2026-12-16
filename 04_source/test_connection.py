# NOCIS - Database Connection Test

from database import get_connection


try:
    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute("SELECT current_database();")
            database_name = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*)
                FROM information_schema.tables
                WHERE table_schema = 'public'
                AND table_type = 'BASE TABLE';
            """)

            table_count = cursor.fetchone()[0]

            print("=" * 45)
            print("NOCIS - Database Connection Test")
            print("=" * 45)
            print("Connection: SUCCESSFUL")
            print(f"Database: {database_name}")
            print(f"Total tables: {table_count}")
            print("=" * 45)

except Exception as error:
    print("Connection failed:", error)
    raise SystemExit(1)