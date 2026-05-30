# 👥 13. Horizontal Scaling

> **Instead of upgrading a single server, what if we add more servers to share the load?**

---

![Horizontal Scaling](images/13_horizontal_scaling.png)

This approach is called **Horizontal Scaling (Scaling Out)** — where we **distribute the workload across multiple machines**.

This approach is better because:

- **More servers = More capacity →** The system can handle increasing traffic more effectively.
- **No Single Point of Failure →** If one server goes down, others can **take over**, improving reliability.
- **Cost-effective →**Instead of investing in a single, super-expensive machine, we can use multiple affordable ones.

But horizontal scaling introduces a new challenge: ***how do clients know which server to connect to?***

This is where a **Load Balancer** comes in.
