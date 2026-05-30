# 💬 24. WebSockets

> **Most web applications use HTTP, which follows a request-response model.**

---

1. The client sends a request.
2. The **server** processes the request and sends a response.
3. If the client needs new data, it must **send another request**.

This works fine for **static web pages** but it's **too slow and inefficient for real-time applications** like: live chat apps, stock market dashboards and online multiplayer games.

With HTTP, the only way to get real-time updates is through **polling** — sending repeated requests every few seconds.

But polling is inefficient because it increases server load and wastes bandwidth, as **most responses are empty** (when there's no new data).

WebSockets solve this problem by allowing **continuous, two-way communication** between the **client and server** over a **single persistent connection**.

![WebSockets](images/24_websockets.jpg)

Here is how WebSockets work:

1. The **client initiates a WebSocket connection** with the server.
2. Once established, the connection **remains open**.
3. **The server can push updates** to the client **at any time**, without waiting for a request.
4. The client can also send messages **instantly to the server.**

This enables real-time interactions and eliminates the need for polling.

WebSockets enable real-time communication between a client and a server, ***but what if a server needs to notify another server when an event occurs?***

Example:

- When a user makes a payment, Stripe needs to notify your application **instantly**.
- If someone pushes code to GitHub, a CI/CD system (e.g., Jenkins) should be triggered automatically.

Enter Webhooks.
