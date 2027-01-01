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


def get_copies(conn, book_id):
    with conn.cursor() as cur:
        cur.execute(
            "SELECT copies FROM books WHERE book_id = %s;",
            (book_id,)
        )
        result = cur.fetchone()
        if result is None:
            return None
        return result[0]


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
        deleted = cur.rowcount > 0
        conn.commit()
        return deleted


def get_members(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT member_id, name FROM members;")
        result = cur.fetchall()
        return result


def add_member(conn, name, email, phone, registration_date):
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO members
            (name, email, phone, registration_date)
            VALUES(%s, %s, %s, %s);
            """,
            (name, email, phone, registration_date)
        )
        conn.commit()


def update_member_name(conn, member_id, name):
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE members SET name = %s WHERE member_id = %s;",
            (name, member_id)
        )
        updated = cur.rowcount > 0
        conn.commit()
        return updated


def update_member_email(conn, member_id, email):
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE members SET email = %s WHERE member_id = %s;",
            (email, member_id)
        )
        updated = cur.rowcount > 0
        conn.commit()
        return updated


def update_member_phone(conn, member_id, phone):
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE members SET phone = %s WHERE member_id = %s;",
            (phone, member_id)
        )
        updated = cur.rowcount > 0
        conn.commit()
        return updated


def delete_member(conn, member_id):
    with conn.cursor() as cur:
        cur.execute(
            "DELETE FROM members WHERE member_id = %s;",
            (member_id,)
        )
        deleted = cur.rowcount > 0
        conn.commit()
        return deleted


def borrow_book(conn, member_id, book_id, due_date):
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT 1 FROM members WHERE member_id = %s;",
                (member_id,)
            )

            if cur.fetchone() is None:
                status = "member_not_found"
            else:
                cur.execute(
                    """
                    SELECT copies
                    FROM books
                    WHERE book_id = %s
                    FOR UPDATE;
                    """,
                    (book_id,)
                )
                result = cur.fetchone()

                if result is None:
                    status = "book_not_found"
                elif result[0] == 0:
                    status = "out_of_stock"
                else:
                    cur.execute(
                        """
                        UPDATE books
                        SET copies = copies - 1
                        WHERE book_id = %s AND copies > 0;
                        """,
                        (book_id,)
                    )

                    if cur.rowcount == 0:
                        status = "out_of_stock"
                    else:
                        cur.execute(
                            """
                            INSERT INTO loans
                            (member_id, book_id, due_date)
                            VALUES (%s, %s, %s);
                            """,
                            (member_id, book_id, due_date)
                        )
                        status = "success"

        conn.commit()
        return status

    except psycopg.Error:
        conn.rollback()
        raise


def return_book(conn, loan_id):
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT book_id, return_date
                FROM loans
                WHERE loan_id = %s
                FOR UPDATE;
                """,
                (loan_id,)
            )
            result = cur.fetchone()

            if result is None:
                status = "loan_not_found"

            elif result[1] is not None:
                status = "already_returned"

            else:
                book_id = result[0]

                cur.execute(
                    """
                    UPDATE loans
                    SET return_date = CURRENT_DATE
                    WHERE loan_id = %s;
                    """,
                    (loan_id,)
                )

                cur.execute(
                    """
                    UPDATE books
                    SET copies = copies + 1
                    WHERE book_id = %s;
                    """,
                    (book_id,)
                )

                status = "success"

        conn.commit()
        return status

    except psycopg.Error:
        conn.rollback()
        raise