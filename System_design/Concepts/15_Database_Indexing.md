# 🗂️ 15. Database Indexing

> **One of the quickest and most effective ways to speed up database read queries is indexing.**

---

Think of it like the index page at the back of a book — instead of flipping through every page, you jump directly to the relevant section.

A **database index** works the same way. It's is a super-efficient lookup table that helps the database quickly locate the required data without scanning the entire table.

![Database Indexing](images/15_database_indexing.png)

An index stores column values along with pointers to the actual data rows in the table.

Indexes are typically created on **columns that are frequently queried**, such as:

- Primary keys
- Foreign keys
- Columns used in WHERE conditions

But be careful — while indexes **speed up reads, they slow down writes** (`INSERT`, `UPDATE`, `DELETE`) since the index needs to be updated whenever data changes.

That's why we should **only index the most frequently accessed columns**.

Learn more about Database Indexes here:

Indexing significantly improves **read performance**, but ***what if even indexing isn't enough, and our database can't handle the growing number of read requests?***

That's where our next database scaling technique **Replication** comes in.
