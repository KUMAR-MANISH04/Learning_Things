# 🔒 6. HTTP/HTTPS

> **Every time you visit a website, your browser and the server communicate using a set of rules called HTTP (Hypertext Transfer Protocol).**

---

That's why most URLs start with `http://` or its secure version, `https://`.

![HTTP/HTTPS](images/06_http_https.jpg)

Here's how it works:

- The **client** sends a request to the server. This request includes a **header** (containing details like the request type, browser type, and cookies) and sometimes a **request body** (which carries additional data, like form inputs).
- The **server** processes the request and responds with an **HTTP response** — either returning the requested data or an error message if something goes wrong.

HTTP has a major security flaw, it **sends data in plain text**. This is a serious problem, especially for sensitive information like passwords, credit card details, and personal data.

That's why modern websites use **HTTPS (Hypertext Transfer Protocol Secure)** instead. HTTPS encrypts all data using **SSL/TLS,** ensuring that even if someone intercepts the request, they can't read or alter it.

But clients and servers don't directly exchange raw HTTP requests and response.

HTTP is just a **protocol** for transferring data but it doesn't define:

- How requests should be structured
- What format responses should be in
- or how different clients should interact with the server.

This is where **APIs (or Application Programming Interfaces)** come in.
