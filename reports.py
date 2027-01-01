def get_active_loans(conn):
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT
                l.loan_id,
                b.title,
                m.name,
                l.loan_date,
                l.due_date
            FROM loans AS l
            JOIN books AS b
                ON l.book_id = b.book_id
            JOIN members AS m
                ON l.member_id = m.member_id
            WHERE l.return_date IS NULL
            ORDER BY l.due_date;
            """
        )
        return cur.fetchall()


def get_overdue_loans(conn):
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT
                l.loan_id,
                b.title,
                m.name,
                l.loan_date,
                l.due_date
            FROM loans AS l
            JOIN books AS b
                ON l.book_id = b.book_id
            JOIN members AS m
                ON l.member_id = m.member_id
            WHERE l.return_date IS NULL
            AND l.due_date < CURRENT_DATE
            ORDER BY l.due_date;
            """
        )
        result = cur.fetchall()
    conn.commit()
    return result