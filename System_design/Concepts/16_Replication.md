# 👥 16. Replication

> **Just like we added more application servers to handle traffic, we can scale our database by creating copiesof it across multiple servers.**

---

![Replication](images/16_replication.png)

Here's how it works:

- We have **one primary database** (also called the **Primary Replica**) that handles all **write operations** (`INSERT`, `UPDATE`, `DELETE`).
- We have **multiple read replicas** that handle **read queries (SELECT)**.
- Whenever data is written to the primary database, it gets copied to the read replicas so that they stay in sync.

Replication improves the read performance since read requests are spread across multiple replicas, reducing the load on each one.

This also improves availability since if the primary replica fails, a read replica can take over as the new primary.

Replication is great for scaling read heavy applications, ***but what if we need to scale writes or store huge amounts of data?***
