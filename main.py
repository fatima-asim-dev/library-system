import os
from datetime import date
from decimal import Decimal, InvalidOperation

import psycopg

from db import (
    get_book_titles, get_copies, update_copies,
    add_book, delete_book, get_members, add_member,
    delete_member, update_member_name, update_member_email,
    update_member_phone, borrow_book, return_book
)
from search import search_books
from reports import get_active_loans, get_overdue_loans


def get_id_input(prompt):
    while True:
        try:
            record_id = int(input(prompt))
        except ValueError:
            print("Please enter a valid numeric ID.")
            continue

        if record_id <= 0:
            print("ID must be greater than zero.")
            continue

        return record_id


def display_menu():
    print("========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. Book management")
    print("2. Member management")
    print("3. Loan management")
    print("4. Reports")
    print("5. Quit")


def view_books(conn):
    book_titles = get_book_titles(conn)
    if book_titles:
        print("Book titles:")
        for book in book_titles:
            print(f"ID: {book[0]} | Title: {book[1]}")
    else:
        print("No books found.")


def update_book_copies_menu(conn):
    book_id = get_id_input("Enter book ID: ")
    current_copies = get_copies(conn, book_id)

    if current_copies is None:
        print("Book not found.")
        return
    try:
        copies = int(input("Enter new number of copies: "))
    except ValueError:
        print("Please enter a valid whole number.")
        return

    if copies < 0:
        print("Number of copies cannot be negative.")
        return
    try:
        update_copies(conn, book_id, copies)
    except psycopg.Error as error:
        conn.rollback()
        print(f"Database error: {error}")
        return
    print("Book copies updated successfully.")


def delete_book_menu(conn):
    book_id = get_id_input("Enter book ID to delete: ")

    try:
        deleted = delete_book(conn, book_id)

    except psycopg.errors.ForeignKeyViolation:
        conn.rollback()
        print("Cannot delete this book because it has existing loan records.")

    except psycopg.Error as error:
        conn.rollback()
        print(f"Database error: {error}")

    else:
        if deleted:
            print("Book deleted successfully.")
        else:
            print("Book not found.")


def view_book_copies(conn):
    book_id = get_id_input("Enter book ID: ")
    copies = get_copies(conn, book_id)

    if copies is None:
        print("Book not found.")
    else:
        print(f"Available copies: {copies}")


def search_books_menu(conn):
    keyword = input("\nEnter a book title to search: ")
    results = search_books(conn, keyword)
    if results:
        print("\nSearch results: ")
        for book in results:
            print(f"ID: {book[0]} | Title: {book[1]}")
    else:
        print("No books found.")


def add_book_menu(conn):
    title = input("Enter book title: ")
    author = input("Enter author: ")
    title = title.strip()
    author = author.strip()
    if not title or not author:
        print("Title and author cannot be empty.")
        return

    price = input("Enter price: ")
    publication_date = input("Enter publication date (YYYY-MM-DD): ")
    copies = input("Enter copies: ")

    try:
        price = Decimal(price)
        publication_date = date.fromisoformat(publication_date)
        copies = int(copies)
    except (ValueError, InvalidOperation):
        print("Invalid input. Please enter valid values.")
        return
    if not price.is_finite():
        print("Price must be a finite number.")
        return
    if price < 0:
        print("Enter a valid price.")
        return
    if copies < 0:
        print("Enter a valid number of copies.")
        return
    try:
        add_book(conn, title, author, price, publication_date, copies)
    except psycopg.Error as error:
        conn.rollback()
        print(f"Database error: {error}")
        return
    print("Book added successfully.")


def display_book_menu():
    print("\n========== BOOK MANAGEMENT ==========")
    print("1. View books")
    print("2. Search books")
    print("3. Add a new book")
    print("4. View book copies")
    print("5. Update book copies")
    print("6. Delete a book")
    print("7. Back to main menu")


def book_management_menu(conn):
    while True:
        display_book_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            view_books(conn)
        elif choice == "2":
            search_books_menu(conn)
        elif choice == "3":
            add_book_menu(conn)
        elif choice == "4":
            view_book_copies(conn)
        elif choice == "5":
            update_book_copies_menu(conn)
        elif choice == "6":
            delete_book_menu(conn)
        elif choice == "7":
            break
        else:
            print("Invalid choice. Try again.")


def display_member_menu():
    print("\n========== MEMBER MANAGEMENT ==========")
    print("1. View members")
    print("2. Add a member")
    print("3. Update member details")
    print("4. Delete a member")
    print("5. Back to main menu")


def display_loan_menu():
    print("\n========== LOAN MANAGEMENT ==========")
    print("1. Borrow a book")
    print("2. Return a book")
    print("3. Back to main menu")


def borrow_book_menu(conn):
    member_id = get_id_input("Enter member ID: ")
    book_id = get_id_input("Enter book ID: ")
    due_date = input("Enter due date (YYYY-MM-DD): ")

    try:
        due_date = date.fromisoformat(due_date)
        if due_date < date.today():
            print("Due date cannot be in the past.")
            return
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return

    try:
        status = borrow_book(conn, member_id, book_id, due_date)
    except psycopg.Error as error:
        print(f"Database error: {error}")
        return

    if status == "member_not_found":
        print("Member not found. Enter a valid Member ID.")
    elif status == "book_not_found":
        print("Book not found.")
    elif status == "out_of_stock":
        print("Sorry, your required book is out of stock")
    elif status == "success":
        print("Congratulations! Book borrowed successfully.")


def return_book_menu(conn):
    loan_id = get_id_input("Enter loan ID: ")
    try:
        status = return_book(conn, loan_id)
    except psycopg.Error as error:
        print(f"Database error: {error}")
        return

    if status == "loan_not_found":
        print("Loan not found.")
    elif status == "already_returned":
        print("This book has already been returned.")
    elif status == "success":
        print("Book returned successfully.")


def loan_management_menu(conn):
    while True:
        display_loan_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            borrow_book_menu(conn)
        elif choice == "2":
            return_book_menu(conn)
        elif choice == "3":
            break
        else:
            print("Invalid choice. Try again.")


def view_members(conn):
    members = get_members(conn)
    if members:
        print("\nRegistered members:")
        for member in members:
            print(f"ID: {member[0]} | Name: {member[1]}")
    else:
        print("No members found.")


def add_member_menu(conn):
    name = input("Enter name: ")
    email = input("Enter email: ")
    name = name.strip()
    email = email.strip()
    if not name or not email:
        print("Name and email cannot be empty.")
        return
    phone = input("Enter phone: ").strip()
    registration_date = date.today()
    if not phone:
        phone = None
    try:
        add_member(conn, name, email, phone, registration_date)
    except psycopg.errors.UniqueViolation:
        conn.rollback()
        print("This email is already registered. Please use another email.")
        return
    except psycopg.Error as error:
        conn.rollback()
        print(f"Database error: {error}")
        return
    print("Member added successfully.")


def update_member_menu(conn):
    member_id = get_id_input("Enter member ID: ")
    print("1. Name")
    print("2. Email")
    print("3. Phone")
    choice = input("What do you want to update? ")

    try:
        if choice == "1":
            name = input("Enter new name: ").strip()
            if not name:
                print("Name cannot be empty.")
                return
            updated = update_member_name(conn, member_id, name)
            if updated:
                print("Name updated successfully.")
            else:
                print("Member not found.")

        elif choice == "2":
            email = input("Enter new email: ").strip()
            if not email:
                print("Email cannot be empty.")
                return
            updated = update_member_email(conn, member_id, email)
            if updated:
                print("Email updated successfully.")
            else:
                print("Member not found.")

        elif choice == "3":
            phone = input("Enter new phone: ").strip()
            if not phone:
                phone = None
            updated = update_member_phone(conn, member_id, phone)
            if updated:
                print("Phone updated successfully.")
            else:
                print("Member not found.")

        else:
            print("Invalid choice.")
            return

    except psycopg.errors.UniqueViolation:
        conn.rollback()
        print("This email is already registered. Please use another email.")
    except psycopg.Error as error:
        conn.rollback()
        print(f"Database error: {error}")


def delete_member_menu(conn):
    member_id = get_id_input("Enter member ID: ")
    try:
        deleted = delete_member(conn, member_id)
    except psycopg.errors.ForeignKeyViolation:
        conn.rollback()
        print("Cannot delete this member as they have existing loan records.")
    except psycopg.Error as error:
        conn.rollback()
        print(f"Database error: {error}")
    else:
        if deleted:
            print("Member deleted successfully.")
        else:
            print("Member not found.")


def member_management_menu(conn):
    while True:
        display_member_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            view_members(conn)
        elif choice == "2":
            add_member_menu(conn)
        elif choice == "3":
            update_member_menu(conn)
        elif choice == "4":
            delete_member_menu(conn)
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")


def display_reports_menu():
    print("\n========== REPORTS ==========")
    print("1. View active loans")
    print("2. View overdue loans")
    print("3. Back to main menu")


def view_active_loans(conn):
    loans = get_active_loans(conn)

    if loans:
        print("\nActive Loans:")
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


def view_overdue_loans(conn):
    loans = get_overdue_loans(conn)

    if loans:
        print("\nOverdue Loans:")
        for loan in loans:
            print(
                f"Loan ID: {loan[0]} | "
                f"Book: {loan[1]} | "
                f"Member: {loan[2]} | "
                f"Loan Date: {loan[3]} | "
                f"Due Date: {loan[4]}"
            )
    else:
        print("No overdue loans.")


def reports_menu(conn):
    while True:
        display_reports_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            view_active_loans(conn)
        elif choice == "2":
            view_overdue_loans(conn)
        elif choice == "3":
            break
        else:
            print("Invalid choice. Try again.")


def main():
    with psycopg.connect(
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"]
    ) as conn:
        while True:
            display_menu()
            choice = input("Enter your choice: ")
            if choice == "1":
                book_management_menu(conn)
            elif choice == "2":
                member_management_menu(conn)
            elif choice == "3":
                loan_management_menu(conn)
            elif choice == "4":
                reports_menu(conn)
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
