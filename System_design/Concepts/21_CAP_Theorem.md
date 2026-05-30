# 📐 21. CAP Theorem

> **As we scale our system across multiple servers, databases, and data centers, we enter the world of distributed systems.**

---

One of the fundamental principles of distributed systems is the **CAP Theorem**, which states that: No distributed system can achieve all three of the following at the same time:

![CAP Theorem](images/21_cap_theorem.jpg)

- **Consistency (C)** **→** Every node always returns the **most recent data**.
- **Availability (A)** **→** The system **always responds** to requests, even if some nodes are down (but the data may not be the latest).
- **Partition Tolerance (P)** **→** The system continues operating even if there's a **network failure** between nodes.

Since **network failures (P) are inevitable**, we must choose between:

- **Consistency + Partition Tolerance (CP)** → Ensures every request gets the latest data but may reject requests during failures. Example: **SQL databases like MySQL**.
- **Availability + Partition Tolerance (AP)** → Ensures the system always responds, even if some data is stale. Example: **NoSQL databases like Cassandra and DynamoDB**.

In distributed NoSQL databases, achieving **instant consistency** across all servers **is too slow**.

Instead, we use **Eventual Consistency** — which means:

- **Not all nodes are updated instantly**, but given enough time, they **eventually** sync and return the same data.
- This allows the system to remain **highly available and fast**, even under extreme loads.

**How Eventual Consistency Works:**

1. A user updates data in **one replica** of the database.
2. The system **immediately** acknowledges the update, ensuring **high availability**.
3. The update is then **propagated asynchronously to other replicas**.
4. After a short delay, all replicas have the latest data, ensuring **consistency over time**.
