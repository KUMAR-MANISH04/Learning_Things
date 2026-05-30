# 🗄️ 10. Databases

> **If our application deals with small amounts of data, we could store it in memory.**

---

But modern applications handle **massive volumes of data** — far more than what memory can efficiently handle.

That's why we need a **dedicated server for storing and managing data** — a **database**.

A database is the backbone of any application.It ensures that data is stored, retrieved, and managed efficiently while keeping it secure, consistent, and durable.

When a client requests to **store** or **retrieve** data, the **server communicates with the database**, fetches the required information, and returns it to the client.

![Databases](images/10_databases.png)

But not all databases are the same. Different applications have different **scalability, performance, and consistency** requirements, which is choosing the right type of database is important.

In system design, we typically choose between **SQL and NoSQL databases**.
