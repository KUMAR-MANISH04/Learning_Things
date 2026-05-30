# 🥞 18. Vertical Partitioning

> **Imagine we have a User table that stores:**

---

- profile details (name, email, profile picture)
- login history (last_login, IP addresses)
- and billing information (billing address, payment details)

As this table **grows**, queries become **slower** because the database must scan **many columns** even when a request only needs a **few specific fields.**

To optimize this, we use **Vertical Partitioning where we split user table into smaller, more focused tables** based on usage patterns.

![Vertical Partitioning](images/18_vertical_partitioning.png)

- **User_Profile** → Stores name, email, profile picture.
- **User_Login** → Stores login timestamps.
- **User_Billing** → Stores billing address, payment details.

This improves **query performance** since each request only scans **relevant columns** instead of the entire **table**.

It reduces **unnecessary disk I/O**, making data retrieval quicker.

However, no matter how much we optimize the database, **retrieving data from disk is always slower than retrieving from memory**.

***What if we could store frequently accessed data in memory for lightning-fast access?***

This is called **caching**.
