# ⏳ 28. Rate Limiting

> **Imagine a bot starts making thousands of requests per second to your website.**

---

Without restrictions, this could:

- **Crash your servers** by consuming all available resources.
- **Increase cloud costs** due to excessive API usage.
- and **degrade performance** for legitimate users.

Rate Limiting **restricts the number of requests** a client can send within a specific time frame.

![Rate Limiting](images/28_rate_limiting.jpg)

**Here's How It Works:**

1. Every user or IP address is assigned a **request quota** (e.g., **100 requests per minute**).
2. If they **exceed this limit**, the server **blocks additional requests temporarily** and **returns an error (HTTP 429 — Too Many Requests)**.

There are various rate limiting algorithms. Some of the popular ones are:

- **Fixed Window** → Limits requests based on a fixed time window (e.g., 100 requests per minute).
- **Sliding Window** → More flexible version that dynamically adjusts limits to smooth out request bursts.
- **Token Bucket** → Users get **tokens** for requests, which **replenish over time** at a fixed rate.

We don't need to implement our own rate limiting system - this can be handled by something called an **API gateway**.
