# ✂️ 17. Sharding

> **Let's say our service now has millions of users,and our database has grown toterabytes of data.**

---

A **single database server** will eventually struggle to handle all this data efficiently.

Instead of keeping everything in one place, we **split the database into smaller, more manageable pieces** and distribute them across **multiple servers**.

![Sharding](images/17_sharding.jpg)

This technique is called **Sharding**.

- We divide the database into smaller parts called **shards**.
- Each **shard contains a subset** of the total data.
- Data is distributed based on a **sharding key** (e.g., **user ID**).

By distributing data this way, we:

- **Reduce database load** → Each shard handles **only a portion** of queries.
- **Speed up read and write performance** → Queries are distributed across multiple shards instead of hitting a single database.

Sharding is also referred to as horizontal partitioning since it splits data by rows.

***But what if the issue isn't the number of rows, but rather the number of columns?***

In such cases, we use **Vertical Partitioning**, where we **split the database by columns**. Let's explore that next.
