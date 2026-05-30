# 🔄 30. Idempotency

> **In distributed systems, network failures and service retries are common. If a user accidentally refreshes a payment page, the system might receive two payment requests instead of one.**

---

![Idempotency](images/30_idempotency.jpg)

Idempotency ensures that **repeated requests** produce the **same result** as if the request was made **only once**.

**Here's how it works:**

1. Each request is assigned a **unique ID** (e.g., `request_1234`).
2. Before processing, the system checks if the request **has already been handled**.
3. If yes → It **ignores the duplicate request**.
4. If no → It **processes the request normally**.

Idempotency prevents duplicate transactions and ensures data consistency in distributed systems.
