# 🔔 25. Webhooks

> **Instead of constantly polling an API to check if an event has occured, Webhooks allow a server to send an HTTP request to another server as soon as the event occurs.**

---

![Webhooks](images/25_webhooks.jpg)

Here's how it works:

- The **receiver (your app)** registers a webhook URL with the **provider (e.g., Stripe, GitHub, Twilio)**.
- When an event occurs (e.g., user makes a payment), the **provider sends an HTTP POST request to the webhook URL** with event details.
- Your app **processes the incoming request** and updates data accordingly.

This saves server resources and reduces unnecessary API calls.
