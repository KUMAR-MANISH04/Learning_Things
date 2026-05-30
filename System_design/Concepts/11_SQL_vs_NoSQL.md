# 📊 11. SQL vs NoSQL

> **SQL databases store data in tables with a strict predefined schema and follow the ACID properties.**

---

![SQL vs NoSQL](images/11_sql_vs_nosql.jpg)

- **Atomicity** - A transaction is **all-or-nothing** (it either completes fully or not at all).
- **Consistency** — Data always remains **valid** and follows defined rules.
- **Isolation** — Transactions **don't interfere** with each other.
- **Durability** — Once data is saved, it **won't be lost**, even if the system crashes.

Because of these guarantees, SQL databases are ideal for applications that require **strong consistency and structured relationships**, such as **banking systems**.

NoSQL databases on the other hand are designed for **high scalability and performance**.

They **don't require a fixed schema** and use different data models, including:

- **Key-Value Stores** — Fast lookups for simple key-value pairs (e.g., Redis).
- **Document Stores** — Store flexible, JSON-like documents (e.g., MongoDB).
- **Graph Databases** — Best for highly connected data (e.g., Neo4j).
- **Wide-Column Stores** — Optimized for large-scale, distributed data (e.g., Cassandra).

So, **which one should you use?** It depends on the system requirements.

- If you need **structured, relational data with strong consistency** → **SQL is a better choice.**
- If you need **high scalability, flexible schemas, or fast reads/writes at scale** → **NoSQL is a better choice.**

Many modern applications **use both SQL and NoSQL together.**

For example, an e-commerce platform might:

- Store customer orders in SQL (because they require strict consistency).
- and store Product recommendations in NoSQL (because they need flexible and fast lookups).
