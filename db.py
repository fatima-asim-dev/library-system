import psycopg


def main():
    with psycopg.connect(
        dbname="library_db",
        user="fatimaasim"
    ) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM books;")
            result = cur.fetchone()
            print(f"Total books: {result[0]}")


if __name__ == "__main__":
    main()