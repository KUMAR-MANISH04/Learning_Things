# 🖥️ Client-Server & Communication

> **The foundational architectural pattern where "clients" (AI Agents) request services and "servers" (Tools/APIs) provide them.**

---

## Phase 1: Core Foundations & Pre-requisites

### Prerequisites
* **API Basics:** Understanding REST and JSON (see [02_API_Basics.md](02_API_Basics.md)).
* **JSON-RPC Knowledge:** Understanding the difference between resource-based and action-based APIs.

### Definition
**Client-Server Architecture** is a distributed application structure that partitions tasks between providers of a resource or service (**Servers**) and service requesters (**Clients**). In the context of AI, the **AI Agent is the Client**, and the **Tools/APIs are the Servers**.

### The Problem it Solves
* **Separation of Concerns:** The AI doesn't need to know *how* to calculate taxes; it just needs to know *who* to ask.
* **Security:** Sensitive data and logic stay on the server, while the agent only receives the necessary output.
* **Centralization:** Many agents can call the same server for shared data (e.g., a shared inventory database).

### The Solution
A standardized communication protocol (like REST or JSON-RPC) allows the Agent to send a request and wait for a response without needing to know the server's internal language.

### Real-World Example — MCP (Model Context Protocol)
The Model Context Protocol (MCP) is a modern example of this. An AI (Client) connects to an MCP Server (which might hold your local files or a database). The Client sends a request, and the Server returns the data or performs the action.

### Trade-off Table

| Protocol | Style | Best For | Complexity |
|----------|-------|----------|------------|
| **REST** | Resource-based | CRUD (Create/Read/Update/Delete) | Low |
| **JSON-RPC** | Action-based | Calling specific remote functions | Medium |
| **WebSocket** | Real-time | Continuous data streams (e.g., chat) | High |

### 🧩 Mini-Quiz
> **Q:** In a Function Calling scenario, who is the Client and who is the Server?
> <details><summary>Answer</summary>The <b>AI Agent/Application</b> is the Client (requesting an action), and the <b>External API or Database</b> is the Server (providing the action/result).</details>

---

## Phase 2: Anatomy & Internal Mechanisms

### The Request-Response Loop
Clients and Servers communicate via a structured sequence.

![Client Server Loop](images/client_server.png)

### JSON-RPC: The Language of Remote Functions
While REST is common, **JSON-RPC** is often used for direct function calls because it is extremely simple:

```json
{
  "jsonrpc": "2.0",
  "method": "subtract",
  "params": [42, 23],
  "id": 1
}
```

### Key Differences: REST vs. JSON-RPC
* **REST:** `GET /users/123` (Focus on the *Object*)
* **JSON-RPC:** `{"method": "get_user_details", "params": {"id": 123}}` (Focus on the *Action*)

### 🃏 Flashcard
> **Front:** What does "Statelessness" mean in Client-Server architecture?
> <details><summary>Flip</summary>Each request from a client must contain all the information necessary for the server to understand it. The server doesn't "remember" previous requests on its own.</details>

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

### At Scale
* **Load Balancing:** Distributing agent requests across multiple servers to prevent any one server from crashing.
* **Caching:** Storing the server's response so if another agent asks the same thing, you don't have to call the server again (saves money and time).

### Edge Cases & Bottlenecks
* **Timeout:** The agent waits too long for the server to respond and crashes.
* **Payload Bloat:** Sending unnecessary data back to the LLM, eating up the context window.

### Anti-Patterns
* ❌ **Coupling the Agent to the Server:** Writing code that only works if the server is in a specific language (e.g., Python).
* ❌ **No Retries:** If the server has a tiny glitch, the whole agentic workflow fails.
* ✅ **Circuit Breakers:** If a server is failing repeatedly, stop trying to call it for a while to allow it to recover.

---

## Phase 4: Practical Implementation

### Simple JSON-RPC Style Request (Python)

```python
import requests

def call_remote_tool(method, params):
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": 1
    }
    
    response = requests.post("https://api.mytools.com/rpc", json=payload)
    return response.json().get('result')

# The AI Agent 'Client' uses it like this:
result = call_remote_tool("calculate_tax", {"income": 50000, "state": "CA"})
print(f"Agent received result: {result}")
```

---

## Phase 5: Interview Preparation

### Q1: "Why would you choose JSON-RPC over REST for an AI tool-calling system?"
<details><summary><b>Answer</b></summary>
JSON-RPC is often better for <b>Function Calling</b> because its structure mirrors a function call (Method + Parameters) exactly. REST is designed around 'Resources' (URLs), which can get awkward when you just want to trigger a complex action that doesn't map easily to a simple 'Object'.
</details>

### Q2: "What is an MCP Server and how does it change the Agent landscape?"
<details><summary><b>Answer</b></summary>
MCP (Model Context Protocol) standardizes how Agents (Clients) connect to data sources (Servers). Instead of writing a unique integration for every database, you write one <b>MCP Server</b>, and any MCP-compliant Agent can instantly use all its tools and data. It decouples the 'AI Brain' from the 'Data Source'.
</details>

---

## Phase 6: Summary Cheatsheet & Action Plan

### 📋 TL;DR
* **Client:** The requester (Agent).
* **Server:** The provider (API/Database).
* **JSON-RPC:** Action-oriented communication.
* **Stateless:** Every request is a "fresh" start for the server.

### 📖 Industry Reads
1. **Spec:** [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification) — The official rules.
2. **Standard:** [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) — The future of Agent-Tool communication.

### 🚀 Actionable Steps
1. **Inspect Traffic:** Use a tool like Chrome DevTools or Insomnia to look at the JSON requests a website sends to its server.
2. **Build a Mock Server:** Use Flask or FastAPI to create a simple server that returns a "Hello" JSON when called.
3. **Compare Protocols:** Try to perform the same action (e.g., adding two numbers) using a REST endpoint vs. a JSON-RPC payload.

### 🧭 Next Topic
> How do we ensure the data we exchange is valid and safe? → [06_JSON_and_JSON_Schema.md](06_JSON_and_JSON_Schema.md)
