# 🚪 29. API Gateways

> **An API Gateway is a centralized service that handles authentication, rate limiting, logging and monitoring, and request routing.**

---

Imagine a **microservices-based application** with multiple services.

Instead of exposing each service **directly**, an **API Gateway** acts as a **single entry point** for all client requests.

![API Gateways](images/29_api_gateways.jpg)

**How API Gateways Work:**

1. The **client sends a request** to the API Gateway.
2. The Gateway **validates the request** (e.g., authentication, rate limits).
3. It **routes the request** to the appropriate micro-service.
4. The response is sent back **through the Gateway** to the client.

API gateway simplifies API management and improves scalability and security.
