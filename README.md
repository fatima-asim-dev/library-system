

# Library Management System

A simple Library Management System built with Python and PostgreSQL. It allows librarians to manage books and members, handle book borrowing and returning, and generate loan reports.

## Features

### Book Management
- View all books.
- Search books by title.
- Add new books.
- View available copies.
- Update book copies.
- Delete books.

### Member Management
- View registered members.
- Add new members.
- Update member details (name, email and phone).
- Delete members.

### Loan Management
- Borrow books for registered members.
- Return borrowed books.
- Check book availability before borrowing.
- Prevent invalid borrowing and duplicate returns.

### Reports
- View active loans.
- View overdue loans.

## Technologies Used

- Python
- PostgreSQL
- Psycopg 3

## Project Structure

```text
library-system/
│
├── main.py           # Handles CLI menus and user interaction
├── db.py             # Contains database operations
├── search.py         # Contains book-search functionality
├── reports.py        # Retrieves active and overdue loan reports
├── schema.sql        # Creates database tables and constraints
├── seed.sql          # Inserts sample data
├── requirements.txt  # Lists Python dependencies
├── LICENSE           # MIT License
├── .gitignore        # Excludes unnecessary and sensitive files
└── README.md         # Project documentation
```

## Setup PostgreSQL

The following instructions are for Ubuntu/Linux.

First, check your Linux username in the Ubuntu terminal (outside psql):

```bash
whoami
```

Follow these steps to install and configure PostgreSQL.

1. Update package lists:

```bash
sudo apt update
```

2. Install PostgreSQL:

```bash
sudo apt install postgresql postgresql-contrib
```

3. Verify installation:

```bash
psql --version
```

4. Start PostgreSQL:

```bash
sudo service postgresql start
```

5. Check service status:

```bash
sudo service postgresql status
```

6. Press `q` to exit the status screen.

7. Check PostgreSQL clusters:

```bash
pg_lsclusters
```

8. Open PostgreSQL as the administrator:

```bash
sudo -u postgres psql
```

Now, inside psql (the `postgres=#` prompt), create a PostgreSQL role.

9. Create a role using your Linux username:

```sql
CREATE ROLE <your_linux_username> WITH LOGIN CREATEDB;
```

Replace `<your_linux_username>` with your actual Linux username, without the angle brackets.

10. Create the database:

```sql
CREATE DATABASE library_db OWNER <your_linux_username>;
```

11. Exit PostgreSQL:

```sql
\q
```

## Initialize the Database

Make sure you are inside the project directory.

1. Create the database tables:

```bash
psql -d library_db -f schema.sql
```

2. Insert sample data:

```bash
psql -d library_db -f seed.sql
```

The sample database contains 20 books, 20 members and 18 loan records, including active, overdue and returned loans.

**Note:** Run `seed.sql` only once on an empty database.

3. Verify the tables:

```bash
psql -d library_db
```

Inside psql, run:

```sql
\dt
```

You should see:

- books
- members
- loans

Exit PostgreSQL:

```sql
\q
```

## Python Environment Setup

Make sure you are inside the project directory.

1. Create a virtual environment:

```bash
python3 -m venv .venv
```

2. Activate the virtual environment:

```bash
source .venv/bin/activate
```

3. Upgrade pip:

```bash
python -m pip install --upgrade pip
```

4. Install project dependencies:

```bash
pip install -r requirements.txt
```

## Database Configuration

The application uses environment variables for its database connection instead of hardcoding the PostgreSQL username and database name.

Set the following variables in your Ubuntu terminal:

```bash
export DB_NAME=library_db
export DB_USER="$(whoami)"
```

These variables must be set again when opening a new terminal session.

## Running the Application

Make sure PostgreSQL is running, your virtual environment is activated, and the database environment variables are set.

Run:

```bash
python main.py
```

The application opens a command-line menu with five main sections:

1. Book Management
2. Member Management
3. Loan Management
4. Reports
5. Quit

Select an option and follow the instructions displayed in the terminal.

## Database Design

The project uses three relational tables:

- **books:** Stores book information, prices, publication dates and available copies.
- **members:** Stores registered member details and registration dates.
- **loans:** Records book borrowing and returning information, including loan dates, due dates and return dates.

Primary keys, foreign keys, UNIQUE constraints and CHECK constraints are used to maintain data integrity.


## Author

**Fatima Asim**

- GitHub: [fatima-asim-dev](https://github.com/fatima-asim-dev)
- LinkedIn: [Fatima Asim](https://linkedin.com/in/fatima-asim-69291543a)

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
