# ⚡ 5. Latency

> **Whenever a client communicates with a server, there's always some delay. One of the biggest causes of this delay is physical distance.**

---

![Latency](images/05_latency.jpg)

For example, if our server is in **New York**, but a user in **India** sends a request, the data has to travel halfway across the world — and then the response has to make the same long trip back.

This round-trip delay is called **latency** — the total time it takes for data to travel between the client and the server. High latency can make applications feel slow and unresponsive.

One way to **reduce latency** is by deploying our service across **multiple data centers worldwide**.

This way, users can connect to the **nearest** server instead of waiting for data to travel across the globe.

***Once a connection is made, how do clients and servers actually communicate?***
