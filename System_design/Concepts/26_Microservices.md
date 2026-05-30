# 🧱 26. Microservices

> **Traditionally, applications were built using a monolithic architecture, where:**

---

- All features (e.g., authentication, payments, orders, shipping) are inside **one large codebase**.
- If one part of the system **fails or needs scaling**, the **entire system** is affected.
- **Deployment is risky** — one bad update can take down the entire app.

**Example:** Imagine an e-commerce app where the **order**, **payment, inventory**, and **shipping**modules are all tightly connected in a **single codebase**.

If the inventory system crashes, the entire app could go down.

Monoliths work **fine for small applications**, but for **large-scale systems**, they become **hard to manage, scale, and deploy**.

The solution is to break down your application into smaller, independent services called **micro-services** that work together.

![Microservices](images/26_microservices.png)

Each **microservice**:

1. Handles **a single responsibility**
2. Has its **own database and logic**, so it can scale **independently**.
3. Communicates with other microservices using **APIs or message queues**.

This way services can be scaled and deployed individually without affecting the entire system.

However, when multiple microservices need to communicate, direct **API calls** aren't always efficient — this is where **Message Queues** come in.
