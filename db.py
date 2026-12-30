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
    try:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM books WHERE book_id = %s;",
                (book_id,)
            )
            if cur.rowcount == 0:
                print("Book not found.")
                return
            conn.commit()
            print("Book deleted successfully.")
    except psycopg.errors.ForeignKeyViolation:
        conn.rollback()
        print("Can't delete this book as it is borrowed by some member.")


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
        conn.commit()


def update_member_email(conn, member_id, email):
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE members SET email = %s WHERE member_id = %s;",
            (email, member_id)
        )
        conn.commit()


def update_member_phone(conn, member_id, phone):
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE members SET phone = %s WHERE member_id = %s;",
            (phone, member_id)
        )
        conn.commit()


def delete_member(conn, member_id):
    try:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM members WHERE member_id = %s;",
                (member_id,)
            )
            if cur.rowcount == 0:
                print("Member not found.")
                return
            conn.commit()
            print("Member deleted successfully.")
    except psycopg.errors.ForeignKeyViolation:
        conn.rollback()
        print("Cannot delete this member as they have existing loan records.")


def borrow_book(conn, member_id, book_id, due_date):
    try:
        with conn.transaction():
            with conn.cursor() as cur:
                copies = get_copies(conn, book_id)

                if copies is None:
                    print(f"Book with ID {book_id} does not exist.")
                    return

                if copies == 0:
                    print("Sorry, this book is currently out of stock.")
                    return
                cur.execute(
                    "SELECT 1 FROM members WHERE member_id = %s;",
                    (member_id,)
                )
                if cur.fetchone() is None:
                    print(f"Member with ID {member_id} does not exist.")
                    return
                cur.execute(
                    """
                    UPDATE books
                    SET copies = copies - 1
                    WHERE book_id = %s AND copies > 0;
                    """,
                    (book_id,)
                )
                if cur.rowcount == 0:
                    print("Sorry, this book is currently out of stock.")
                    return
                cur.execute(
                    """
                    INSERT INTO loans (member_id, book_id, due_date)
                    VALUES(%s, %s, %s);
                    """,
                    (member_id, book_id, due_date)
                )
        print("Book borrowed successfully.")
    except psycopg.errors.ForeignKeyViolation:
        print("Unable to complete the borrowing operation.")


def return_book(conn, loan_id):
    try:
        with conn.transaction():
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
                    print("Loan not found.")
                    return
                if result[1] is not None:
                    print("This book has already been returned.")
                    return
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
        print("Book returned successfully.")
    except psycopg.Error as e:
        print(f"Database error: {e}")


def main():
    with psycopg.connect(
        dbname="library_db",
        user="fatimaasim"
    ) as conn:
        # add_book(
        #     conn, "The Alchemist", "Paulo Coelho", 15.00,
        # "1988-01-01", 4
        # )
        # delete_book(conn, 5)
        # update_copies(conn, 2, 8)
        # delete_member(conn, 4)
        # borrow_book(conn, 3, 2, "2027-01-15")
        # borrow_book(conn, 999, 2, "2027-01-15")
        # return_book(conn, 999)
        book_title = get_book_titles(conn)
        print("Book titles:")
        for book in book_title:
            print(f"ID: {book[0]} | Title: {book[1]}")


if __name__ == "__main__":
    main()
