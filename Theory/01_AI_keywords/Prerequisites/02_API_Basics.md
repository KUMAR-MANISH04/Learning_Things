# 🔌 API Basics (REST & JSON)

> **The bridge between the AI model and the rest of the software world. Understanding how systems talk to each other via structured requests and responses.**

---

## Phase 1: Core Foundations & Pre-requisites

### Prerequisites
* **Basic Web Knowledge:** Understanding that websites send and receive data.
* **JSON Syntax:** Familiarity with key-value pairs `{ "key": "value" }`.

### Definition
An **API (Application Programming Interface)** is a set of rules that allow one software application to interact with another. **REST (Representational State Transfer)** is the most common architectural style for these interactions, typically using **JSON** as the data format.

### The Problem it Solves
* **System Isolation:** Without APIs, an AI model couldn't check the weather, query a database, or send an email.
* **Standardization:** APIs provide a predictable way to exchange data, regardless of the programming language used.

### The Solution
By using HTTP methods (GET, POST) and structured data (JSON), applications can request specific actions or data from a server and receive a predictable result.

### Real-World Example — Weather App
When you ask an AI for the weather, it doesn't "know" it. It sends a **GET request** to a Weather API (like OpenWeatherMap), receives a **JSON response** with the temperature, and then tells you.

### Trade-off Table

| Feature | REST (JSON) | GraphQL | RPC (gRPC) |
|---------|-------------|---------|------------|
| **Flexibility** | High | Very High | Low |
| **Performance** | Medium | High | Very High |
| **Simplicity** | Highest | Low | Medium |
| **Standard** | Industry Default | Emerging | High-perf Internal |

### 🧩 Mini-Quiz
> **Q:** What does a "401 Unauthorized" status code mean?
> <details><summary>Answer</summary>It means your API Key or authentication token is missing or invalid.</details>

---

## Phase 2: Anatomy & Internal Mechanisms

### The API Lifecycle
Every API interaction follows a Request-Response loop.

![API Lifecycle](images/api_lifecycle.png)

### Anatomy of a Request
* **Endpoint (URL):** `https://api.openai.com/v1/chat/completions`
* **Method:** `POST` (sending data) or `GET` (retrieving data).
* **Headers:** Metadata like `Authorization: Bearer YOUR_API_KEY`.
* **Body:** The actual data payload (usually JSON).

### 🃏 Flashcard
> **Front:** What is the difference between a GET and a POST request?
> <details><summary>Flip</summary><b>GET:</b> Used to retrieve data (parameters are in the URL).<br/><b>POST:</b> Used to send/create data (parameters are in the body).</details>

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

### At Scale
* **Rate Limiting:** APIs often limit how many requests you can make per minute (RPM) or tokens per minute (TPM).
* **Authentication:** Enterprise systems use **OAuth2** or rotating API keys for security.

### Edge Cases & Bottlenecks
* **Latency:** Every API call adds a delay. In AI, "Time to First Token" (TTFT) is critical.
* **Payload Size:** Sending too much data in a JSON body can cause timeouts.

### Anti-Patterns
* ❌ **Hardcoding API Keys:** Never put keys directly in code (use `.env` files).
* ❌ **Missing Error Handling:** Assuming the API will always return "200 OK".
* ✅ **Retry Logic:** Implementing "Exponential Backoff" to handle temporary network glitches.

---

## Phase 4: Practical Implementation

### Making a Request in Python (requests library)

```python
import requests
import json

url = "https://api.example.com/v1/data"
headers = {
    "Authorization": "Bearer sk-12345",
    "Content-Type": "application/json"
}
data = {
    "query": "Give me the latest sales figures",
    "format": "summary"
}

try:
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status() # Check for HTTP errors
    
    result = response.json()
    print(f"Server says: {result['message']}")
    
except requests.exceptions.RequestException as e:
    print(f"API Error: {e}")
```

---

## Phase 5: Interview Preparation

### Q1: "Explain the difference between authentication and authorization in an API context."
<details><summary><b>Answer</b></summary>
<b>Authentication</b> is verifying <i>who</i> the user is (e.g., providing a valid API key). <b>Authorization</b> is verifying <i>what</i> they are allowed to do (e.g., this key can read data but not delete it).
</details>

### Q2: "What is JSON Schema and why is it important for AI?"
<details><summary><b>Answer</b></summary>
JSON Schema is a contract that defines the structure of JSON data (required fields, types, ranges). It is critical for AI because it allows us to tell the model exactly what format its output must follow, making it 100% parseable by our code.
</details>

---

## Phase 6: Summary Cheatsheet & Action Plan

### 📋 TL;DR
* **200 OK:** Success.
* **400 Bad Request:** Your JSON is wrong.
* **401 Unauthorized:** Your key is wrong.
* **429 Too Many Requests:** You are being rate-limited.
* **JSON:** The "language" of APIs.

### 📖 Industry Reads
1. **Docs:** [Mozilla HTTP Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) — The bible of web responses.
2. **Standard:** [JSONSchema.org](https://json-schema.org/) — How to define structured data.

### 🚀 Actionable Steps
1. **Use Postman or cURL:** Make a manual request to a public API (like JSONPlaceholder).
2. **Secure Your Keys:** Set up an `.env` file for your current project.
3. **Parse a Response:** Write a script that extracts a nested value from a complex JSON object.

### 🧭 Next Topic
> How do we give the AI its own "hands" to call these APIs? → [03_Function_Calling_Basics.md](03_Function_Calling_Basics.md)
