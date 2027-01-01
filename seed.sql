-- Sample data for the Library Management System.
-- Run this once after schema.sql on an empty database.
-- Book copies represent copies currently available on the shelf.

BEGIN;

INSERT INTO books
    (book_id, title, author, price, publication_date, copies)
VALUES
    (1, 'The Alchemist', 'Paulo Coelho', 1200.00, '1988-01-01', 4),
    (2, 'Clean Code', 'Robert C. Martin', 3500.00, '2008-08-01', 4),
    (3, 'Python Crash Course', 'Eric Matthes', 4200.00, '2015-11-01', 4),
    (4, 'The Pragmatic Programmer', 'Andrew Hunt and David Thomas', 3900.00, '1999-10-20', 4),
    (5, 'Atomic Habits', 'James Clear', 2800.00, '2018-10-16', 4),
    (6, 'Deep Work', 'Cal Newport', 2500.00, '2016-01-05', 4),
    (7, 'Nineteen Eighty-Four', 'George Orwell', 1800.00, '1949-06-08', 3),
    (8, 'To Kill a Mockingbird', 'Harper Lee', 1900.00, '1960-07-11', 3),
    (9, 'The Hobbit', 'J. R. R. Tolkien', 2200.00, '1937-09-21', 3),
    (10, 'Sapiens', 'Yuval Noah Harari', 3200.00, '2011-01-01', 3),
    (11, 'Thinking, Fast and Slow', 'Daniel Kahneman', 3000.00, '2011-10-25', 3),
    (12, 'The Psychology of Money', 'Morgan Housel', 2300.00, '2020-09-08', 3),
    (13, 'Introduction to Algorithms', 'Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest and Clifford Stein', 7500.00, '1990-01-01', 3),
    (14, 'Designing Data-Intensive Applications', 'Martin Kleppmann', 6500.00, '2017-03-16', 3),
    (15, 'Fluent Python', 'Luciano Ramalho', 5800.00, '2015-08-01', 3),
    (16, 'The Lean Startup', 'Eric Ries', 2700.00, '2011-09-13', 3),
    (17, 'Start with Why', 'Simon Sinek', 2400.00, '2009-10-29', 3),
    (18, 'A Brief History of Time', 'Stephen Hawking', 2100.00, '1988-04-01', 3),
    (19, 'Pride and Prejudice', 'Jane Austen', 1600.00, '1813-01-28', 5),
    (20, 'The Little Prince', 'Antoine de Saint-Exupéry', 1400.00, '1943-04-06', 5);

INSERT INTO members
    (member_id, name, email, phone, registration_date)
VALUES
    (1, 'Rabeel', 'member01@example.com', NULL, CURRENT_DATE - 180),
    (2, 'Aqsa', 'member02@example.com', NULL, CURRENT_DATE - 170),
    (3, 'Sara Ahmed', 'member03@example.com', NULL, CURRENT_DATE - 160),
    (4, 'Andrew Sane', 'member04@example.com', NULL, CURRENT_DATE - 150),
    (5, 'Hira Malik', 'member05@example.com', NULL, CURRENT_DATE - 140),
    (6, 'Usman Abid', 'member06@example.com', NULL, CURRENT_DATE - 130),
    (7, 'Maryam Iqbal', 'member07@example.com', NULL, CURRENT_DATE - 120),
    (8, 'Roheena', 'member08@example.com', NULL, CURRENT_DATE - 110),
    (9, 'Fatimah', 'member09@example.com', NULL, CURRENT_DATE - 100),
    (10, 'Tom Hiddleson', 'member10@example.com', NULL, CURRENT_DATE - 90),
    (11, 'Maha Siddiqui', 'member11@example.com', NULL, CURRENT_DATE - 80),
    (12, 'Sumaira', 'member12@example.com', NULL, CURRENT_DATE - 70),
    (13, 'Noor Fatima', 'member13@example.com', NULL, CURRENT_DATE - 60),
    (14, 'Daniyal', 'member14@example.com', NULL, CURRENT_DATE - 50),
    (15, 'Meerab', 'member15@example.com', NULL, CURRENT_DATE - 40),
    (16, 'Alexander', 'member16@example.com', NULL, CURRENT_DATE - 30),
    (17, 'Iqra Mustafa', 'member17@example.com', NULL, CURRENT_DATE - 20),
    (18, 'Taha Qureshi', 'member18@example.com', NULL, CURRENT_DATE - 15),
    (19, 'Cindy', 'member19@example.com', NULL, CURRENT_DATE - 7),
    (20, 'Rehan Aslam', 'member20@example.com', NULL, CURRENT_DATE);

INSERT INTO loans
    (loan_id, book_id, member_id, loan_date, due_date, return_date)
VALUES
    -- Returned loans (6)
    (1, 1, 1, CURRENT_DATE - 40, CURRENT_DATE - 26, CURRENT_DATE - 24),
    (2, 2, 2, CURRENT_DATE - 35, CURRENT_DATE - 21, CURRENT_DATE - 20),
    (3, 3, 3, CURRENT_DATE - 30, CURRENT_DATE - 16, CURRENT_DATE - 15),
    (4, 4, 4, CURRENT_DATE - 25, CURRENT_DATE - 11, CURRENT_DATE - 9),
    (5, 5, 5, CURRENT_DATE - 22, CURRENT_DATE - 8, CURRENT_DATE - 7),
    (6, 6, 6, CURRENT_DATE - 18, CURRENT_DATE - 4, CURRENT_DATE - 3),

    -- Overdue and not yet returned (6)
    (7, 7, 7, CURRENT_DATE - 30, CURRENT_DATE - 16, NULL),
    (8, 8, 8, CURRENT_DATE - 26, CURRENT_DATE - 12, NULL),
    (9, 9, 9, CURRENT_DATE - 23, CURRENT_DATE - 9, NULL),
    (10, 10, 10, CURRENT_DATE - 20, CURRENT_DATE - 6, NULL),
    (11, 11, 11, CURRENT_DATE - 17, CURRENT_DATE - 3, NULL),
    (12, 12, 12, CURRENT_DATE - 15, CURRENT_DATE - 1, NULL),

    -- Active and not yet overdue (6)
    (13, 13, 13, CURRENT_DATE - 2, CURRENT_DATE + 12, NULL),
    (14, 14, 14, CURRENT_DATE - 1, CURRENT_DATE + 14, NULL),
    (15, 15, 15, CURRENT_DATE - 5, CURRENT_DATE + 10, NULL),
    (16, 16, 16, CURRENT_DATE - 3, CURRENT_DATE + 7, NULL),
    (17, 17, 17, CURRENT_DATE - 4, CURRENT_DATE + 8, NULL),
    (18, 18, 18, CURRENT_DATE - 1, CURRENT_DATE + 20, NULL);

-- Keep SERIAL sequences ahead of the explicitly inserted IDs.
SELECT setval(pg_get_serial_sequence('books', 'book_id'), (SELECT MAX(book_id) FROM books));
SELECT setval(pg_get_serial_sequence('members', 'member_id'), (SELECT MAX(member_id) FROM members));
SELECT setval(pg_get_serial_sequence('loans', 'loan_id'), (SELECT MAX(loan_id) FROM loans));

COMMIT;
