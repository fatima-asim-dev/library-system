/*
The file creates the tables for the library-system project.
*/


CREATE TABLE books (
    book_id SERIAL PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    author VARCHAR(150) NOT NULL,
    price DECIMAL(10, 2) NOT NULL
    CHECK (price >= 0 AND price <> 'NaN'::numeric),
    publication_date DATE,
    copies INTEGER NOT NULL CHECK (copies >= 0)
);


CREATE TABLE members (
    member_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    phone VARCHAR(20),
    registration_date DATE DEFAULT CURRENT_DATE NOT NULL
);


CREATE TABLE loans (
    loan_id SERIAL PRIMARY KEY,
    book_id INTEGER REFERENCES books(book_id) NOT NULL,
    member_id INTEGER REFERENCES members(member_id) NOT NULL,
    loan_date DATE DEFAULT CURRENT_DATE NOT NULL,
    due_date DATE NOT NULL,
    return_date DATE,
    CHECK (due_date >= loan_date),
    CHECK (return_date >= loan_date)
);
