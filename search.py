def search_books(conn, keyword):
    keyword = keyword.strip()
    if not keyword:
        return []
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT book_id, title
            FROM books
            WHERE title ILIKE %s;
            """,
            (f"%{keyword}%",)
        )
        return cur.fetchall()
