# 🏷️ 2. IP Address

> **A client doesn't magically know where a server is, it needs an address to locate and communicate with it.**

---

On the internet, computers identify each other using **IP addresses**, which work like phone numbers for servers.

![IP Address](images/02_ip_address.png)

Every publicly deployed server has a **unique IP address**. When a client wants to interact with a service, it must send requests to the correct IP address.

But there's a problem:

- When we visit a website, we don't type its IP address — we just enter the website name.
- We can't expect users (or even systems) to memorize a string of random numbers for every service they connect to.
- And if we migrate our service to another server, its IP address may change — breaking all direct connections.
