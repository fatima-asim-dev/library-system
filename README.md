# library-system
A simple library management system in Python and PostgreSQL to add, search, issue and return books.


## Setup PostgreSQL
Follow these steps in order to set PostgreSQL up:

It is recommended to check your Linux username first using the following command outside psql:
```bash
whoami
```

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
6. Exit status screen:
Press q to exit.

7. Check PostgreSQL clusters:
```bash
pg_lsclusters
```
8. Open PostgreSQL:
```bash
sudo -u postgres psql
```

Now inside psql (the `postgres=#` prompt) run the following commands.

9. Create a role:
```sql
CREATE ROLE <your_linux_username> WITH LOGIN CREATEDB;
```
10. Create a database:
```sql
CREATE DATABASE library_db OWNER <your_linux_username>;
```
11. Exit PostgreSQL:
Press `\q` to exit.

Now, back in the Ubuntu terminal, execute the  following:

12. Connect to the database:
```bash
psql -d library_db
```

