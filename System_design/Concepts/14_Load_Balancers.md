# ⚖️ 14. Load Balancers

> **A Load Balancer sits between clients and backend servers, acting as a traffic manager that distributes requests across multiple servers.**

---

![Load Balancers](images/14_load_balancers.png)

If one server crashes, the Load Balancer automatically redirects traffic to another healthy server.

***But how does a Load Balancer decide which server should handle the next request?***

It uses **Load Balancing algorithms**, such as:

1. **Round Robin** **→** Requests are sent to servers sequentially, one after another in a loop.
2. **Least Connections** **→** Requests are sent to the server with the fewest active connections.
3. **and IP Hashing** **→** Requests from the same IP address always go to the **same server**, which helps with **session consistency.**

Learn more about load balancing algorithms here:

So far, we've talked about scaling our application servers, but as traffic grows, the volume of data also increases.

At first, we can scale a database **vertically** by adding more CPU, RAM, and storage, but there's a limit to how much a single machine can handle.

So, let's explore other **database scaling techniques** that help manage large volumes of data efficiently.
