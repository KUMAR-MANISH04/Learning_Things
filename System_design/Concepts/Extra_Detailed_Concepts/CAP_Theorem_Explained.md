# 📐 CAP Theorem Explained

> **#24 System Design - CAP Theorem**

---

The **CAP theorem**, introduced by Eric Brewer in 2000, provides a fundamental framework for understanding the **trade-offs** that must be made when designing distributed systems.

![CAP Theorem Explained](images/cap_theorem_explained_1.jpg)

CAP stands for **Consistency**, **Availability**, and **Partition Tolerance**, and the theorem states that:

- **Consistency (C)**: Every read receives the most recent write or an error.
- **Availability (A)**: Every request (read or write) receives a non-error response, without guarantee that it contains the most recent write.
- **Partition Tolerance (P)**: The system continues to operate despite an arbitrary number of messages being dropped (or delayed) by the network between nodes.

In this article, we will explore the the 3 pillars of CAP theorem, trade-offs, and practical design strategies for building resilient and scalable distributed systems.

# 3 Pillars of CAP

## **1. Consistency**

Consistency ensures that **every read receives the most recent write** **or an error**. This means that all working nodes in a distributed system will return the same data at any given time.

![CAP Theorem Explained](images/cap_theorem_explained_2.jpg)

Consistency is crucial for applications where having the most up-to-date data is critical, such as financial systems, where a balance inquiry must reflect the most up-to-date state of an account.

## **2. Availability**

Availability guarantees that **every request (read or write) receives a response**, without ensuring that it contains the most recent write. This means that the system remains **operational** and **responsive**, even if the response from some of the nodes don't reflect most up-to-date data.

![CAP Theorem Explained](images/cap_theorem_explained_3.jpg)

Availability is important for applications that need to remain operational at all times, such as online retail systems.

## **3. Partition Tolerance**

Partition Tolerance means that the **system continues to function despite network partitions** where nodes cannot communicate with each other.

![CAP Theorem Explained](images/cap_theorem_explained_4.jpg)

When there is a network partition, the system must choose between **Consistency** and **Availability**.

Partition Tolerance is essential for distributed systems because network failures can and do happen. A system that tolerates partitions can maintain operations across different network segments.

# The CAP Trade-Off: Choosing 2 out of 3

The CAP theorem asserts that in the presence of a network partition, a distributed system must choose between **Consistency** and **Availability**.

Let's explore these scenarios:

## **CP (Consistency and Partition Tolerance):**

These systems prioritize consistency and can tolerate network partitions, but at the cost of availability. During a partition, the system may reject some requests to maintain consistency.

Traditional relational databases, such as MySQL and PostgreSQL, when configured for strong consistency, prioritize consistency over availability during network partitions.

## **AP (Availability and Partition Tolerance):**

These systems ensure availability and can tolerate network partitions, but at the cost of consistency. During a partition, different nodes may return different values for the same data.

NoSQL databases like Cassandra and DynamoDB are designed to be highly available and partition-tolerant, potentially at the cost of strong consistency.

## **CA (Consistency and Availability):**

In the absence of partitions, a system can be both consistent and available. However, network partitions are inevitable in distributed systems, making this combination impractical.

**Example Systems:** Single-node databases can provide both consistency and availability but aren't partition-tolerant. In a distributed setting, this combination is theoretically impossible.

# Practical Design Strategies

Designing distributed systems requires carefully balancing these trade-offs based on application requirements.

Here are some practical strategies:

## **1. Eventual Consistency**

For many systems, strict consistency isn't always necessary.

Eventual consistency can provide a good balance where updates are propagated to all nodes eventually, but not immediately.

## **2. Strong Consistency**

A model ensuring that once a write is confirmed, any subsequent reads will return that value.

## **3. Tunable Consistency**

Tunable consistency allows systems to adjust their consistency levels based on specific needs, providing a balance between strong and eventual consistency.

Systems like Cassandra allow configuring the level of consistency on a per-query basis, providing flexibility.

## **4. Quorum-Based Approaches:**

Quorum-based approaches use voting among a group of nodes to ensure a certain level of consistency and fault tolerance.

# Beyond CAP: PACELC

While CAP is foundational, it doesn't cover all scenarios.

Daniel Abadi proposed the **[PACELC](https://en.wikipedia.org/wiki/PACELC_theorem)** theorem as an extension by introducing **latency** and **consistency** as additional attributes of distributed systems.

- If there is a partition (P), the trade-off is between availability and consistency (A and C).
- Else (E), the trade-off is between **latency (L)** and **consistency (C)**.

This theorem acknowledges that even when the system is running normally, there's a tradeoff between latency and consistency.

In conclusion, the CAP Theorem is a powerful tool for understanding the inherent trade-offs in distributed system design. It's not about choosing the "best" property, but rather about making informed decisions based on the specific needs of your application.

By carefully evaluating the CAP trade-offs, you can architect robust and resilient systems that deliver the right balance of consistency, availability, and partition tolerance.
