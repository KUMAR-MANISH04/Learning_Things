# 🛡️ 4. Proxy / Reverse Proxy

> **When you visit a website, your request doesn't always go directly to the server — sometimes, it passes through a proxy or reverse proxy first.**

---

A **proxy server** acts as a **middleman** between your device and the internet.

![Proxy / Reverse Proxy](images/04_proxy_reverse_proxy_1.png)

When you request a webpage, the proxy forwards your request to the target server, retrieves the response, and sends it back to you.

Proxy hides your IP address, keeping your location and identity private.

A **reverse proxy** works the other way around. It intercepts client requests and forwards them to backend servers based on predefined rules.

![Proxy / Reverse Proxy](images/04_proxy_reverse_proxy_2.png)

Allowing direct access to servers can pose **security risks**, exposing them to threats like **hackers** and **DDoS attacks**.

A reverse proxy mitigates these risks by acting as a controlled entry point that regulates incoming traffic and hides server IPs.

It can also act as a load balancer, distributing traffic across multiple servers.
