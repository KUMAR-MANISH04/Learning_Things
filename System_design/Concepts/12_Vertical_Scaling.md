# 📈 12. Vertical Scaling

> **As our user base grows, so does the number of requests hitting our application servers.**

---

Initially, a **single server** might be enough to handle the load. But, as traffic increases, that single server can become a bottleneck, slowing everything down.

One of the quickest solutions is to **upgrade the existing server** by adding more CPU, RAM or storage.

![Vertical Scaling](images/12_vertical_scaling.png)

This approach is called **Vertical Scaling (Scaling Up)** — making a single machine more powerful.

But there are some major limitations with this approach:

1. **Hardware limits →** You can't keep upgrading a server forever. Every machine has a maximum capacity.
2. **Cost →** More powerful servers become exponentially more expensive.
3. **Single Point of Failure (SPOF)** **→** if this one server crashes, the entire system **goes down**.

So, while vertical scaling is a quick fix, it's not a long-term solution for handling high traffic and ensuring system reliability.

Lets look at a better approach — one that makes our system more scalable and fault tolerant.
