import psycopg


def get_book_titles(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT book_id, title FROM books;")
        result = cur.fetchall()
        return result


def add_book(conn, title, author, price, publication_date, copies):
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO books(title, author, price, publication_date, copies)
            VALUES(%s, %s, %s, %s, %s);
            """,
            (title, author, price, publication_date, copies)
        )
        conn.commit()


def update_copies(conn, book_id, copies):
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE books SET copies = %s WHERE book_id = %s;",
            (copies, book_id)
        )
        conn.commit()


def delete_book(conn, book_id):
    with conn.cursor() as cur:
        cur.execute(
            "DELETE FROM books WHERE book_id = %s;",
            (book_id,)
        )
    conn.commit()


def main():
    with psycopg.connect(
        dbname="library_db",
        user="fatimaasim"
    ) as conn:
        # add_book(
        #     conn, "The Alchemist", "Paulo Coelho", 15.00,
        # "1988-01-01", 4
        # )
        # delete_book(conn, 3)
        # update_copies(conn, 2, 8)
        book_title = get_book_titles(conn)
        print(f"Book titles:")
        for book in book_title:
            print(f"ID: {book[0]} | Title: {book[1]}")


if __name__ == "__main__":
    main()
