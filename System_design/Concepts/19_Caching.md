# 🚀 19. Caching

> **Caching is used to optimize the performance of a system by storing frequently accessed data in memory instead of repeatedly fetching it from the database.**

---

One of the most common caching strategies is the **Cache Aside Pattern.**

![Caching](images/19_caching.jpg)

Here's how it works:

1. When a user **requests a data**, the application first check the **cache**.
2. If the data is **in the cache**, it's returned **instantly, avoiding a database call**.
3. If the data **is not in the cache**, the application **retrieves it from the database**, stores it in the cache for future requests, and returns it to the user.
4. Next time, the same data is requested, it's served **directly from cache**, making the request much faster.

To prevent outdated data from being served, we use **Time-to-Live (TTL)** — an expiration time set on cached data so it gets **automatically refreshed** after a certain period.

Lets look at the next database scaling technique.
