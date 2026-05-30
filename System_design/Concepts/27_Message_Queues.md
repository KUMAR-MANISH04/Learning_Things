# 📮 27. Message Queues

> **In a monolithic system, functions call each other directly and wait for a response.**

---

But in a **microservices-based system**, this approach is inefficient because:

- If one service is **slow** or **down**, everything waits.
- High traffic can **overload** a single service.
- **Synchronous communication** (waiting for immediate responses) doesn't scale well.

A **Message Queue** enables services to **communicate asynchronously**, allowing requests to be processed **without blocking** other operations.

![Message Queues](images/27_message_queues.jpg)

**Here's How It Works:**

1. A **producer** (e.g., checkout service) **places a message in the queue** (e.g., "Process Payment").
2. The **queue temporarily holds the message** until a **consumer** (e.g., payment service) is ready to process it.
3. The **consumer retrieves the message** and processes it.

Using message queues, we can decouple services and improve the scalability and fault tolerance.

Using message queues, we can prevent overload on internal services within our system.

***But, how do we prevent overload for the public APIs and services we deploy.***

We use **rate limiting**.
