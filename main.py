import psycopg
from db import get_book_titles
from search import search_books
from reports import get_active_loans, get_overdue_loans


def main():
    with psycopg.connect(
        dbname="library_db",
        user="fatimaasim"
    ) as conn:
        book_titles = get_book_titles(conn)
        print("Book titles:")
        for book in book_titles:
            print(f"ID: {book[0]} | Title: {book[1]}")
        keyword = input("\nEnter a book title to search: ")
        results = search_books(conn, keyword)
        if results:
            print("\nSearch results: ")
            for book in results:
                print(f"ID: {book[0]} | Title: {book[1]}")
        else:
            print("No books found.")
        loans = get_active_loans(conn)
        print("\nActive Loans:")
        if loans:
            for loan in loans:
                print(
                    f"Loan ID: {loan[0]} | "
                    f"Book: {loan[1]} | "
                    f"Member: {loan[2]} | "
                    f"Loan Date: {loan[3]} | "
                    f"Due Date: {loan[4]}"
                )
        else:
            print("No active loans.")

        overdue = get_overdue_loans(conn)
        print("\nOverdue Loans:")
        if overdue:
            for loan in overdue:
                print(
                    f"Loan ID: {loan[0]} | "
                    f"Book: {loan[1]} | "
                    f"Member: {loan[2]} | "
                    f"Loan Date: {loan[3]} | "
                    f"Due Date: {loan[4]}"
                )
        else:
            print("No overdue loans.")


if __name__ == "__main__":
    main()
