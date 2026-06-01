# 🌐 Distributed Systems Basics

> **How multiple independent entities (agents) coordinate, communicate, and reach agreement in a decentralized environment.**

---

## Phase 1: Core Foundations & Pre-requisites

### Prerequisites
* **Basic Networking:** Understanding that data travels between nodes.
* **API Basics:** Familiarity with requests and responses (see [02_API_Basics.md](02_API_Basics.md)).

### Definition
A **Distributed System** is a collection of independent computers (or agents) that appear to its users as a single coherent system. In AI, this refers to **Multi-Agent Systems (MAS)** where different agents work together to solve a complex task.

### The Problem it Solves
* **Scalability:** A single agent might be too slow or lack the context window to handle a massive task.
* **Reliability:** If one agent fails, the others can continue (fault tolerance).
* **Specialization:** Different agents can be optimized for different tasks (e.g., one for coding, one for research).

### The Solution
By using **Message Passing**, **Shared State**, and **Consensus Algorithms**, multiple agents can synchronize their efforts without a single point of failure.

### Real-World Example — Travel Booking System
An "Orchestrator Agent" coordinates with a "Flight Agent," a "Hotel Agent," and a "Payment Agent." Each agent is a separate service. They must communicate to ensure that if the payment fails, the hotel and flight are not booked (Atomic Transactions).

### Trade-off Table

| Concept | Centralized | Distributed |
|---------|-------------|-------------|
| **Control** | Absolute | Negotiated |
| **Failure Risk** | Single point of failure | High resilience |
| **Complexity** | Low | High (Network lag, race conditions) |
| **Performance** | Fast (Internal) | Variable (Network overhead) |

### 🧩 Mini-Quiz
> **Q:** What is "Message Passing" in a Multi-Agent system?
> <details><summary>Answer</summary>It is the process of agents sending structured data (like JSON) to each other to share information or request actions, rather than sharing a direct memory space.</details>

---

## Phase 2: Anatomy & Internal Mechanisms

### Coordination & Orchestration
Multi-agent systems require a way to manage work. This can be top-down (Orchestration) or peer-to-peer (Choreography).

![Distributed Coordination](images/dist_systems.png)

### Core Mechanisms
* **Asynchronous Communication:** Agents don't wait for a response; they continue working and handle the result later via a "Callback" or "Promise."
* **Consensus:** When agents disagree (e.g., two agents suggest different solutions), the system needs a rule to decide which one to follow (Voting, LLM-based Critic).
* **State Management:** Storing the current progress in a shared database so any agent can pick up where another left off.

### 🃏 Flashcard
> **Front:** What is "Consensus" in the context of AI agents?
> <details><summary>Flip</summary>The process by which multiple agents agree on a single result or decision, often used to reduce hallucinations by having multiple agents "vote" on an answer.</details>

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

### At Scale
* **Message Queues (RabbitMQ/Kafka):** Used to buffer messages between agents so that if one is busy, the messages aren't lost.
* **Service Discovery:** How an agent finds other agents available to help.

### Edge Cases & Bottlenecks
* **Race Conditions:** Two agents trying to update the same resource at the same time.
* **Deadlocks:** Agent A waiting for Agent B, while Agent B is waiting for Agent A.
* **Network Partition:** When the connection between agents breaks, leading to "Split Brain" scenarios.

### Anti-Patterns
* ❌ **Tight Coupling:** Making Agent A's code depend directly on Agent B's internal logic.
* ❌ **Silent Failures:** An agent stops working but doesn't notify the system, leaving the user waiting forever.
* ✅ **Heartbeats:** Agents periodically send a "ping" to show they are still alive.

---

## Phase 4: Practical Implementation

### Simple Message Passing (Python Mock)

```python
import queue
import threading

# A simple message bus
message_bus = queue.Queue()

def research_agent():
    while True:
        task = message_bus.get()
        print(f"Agent Research: Working on {task}")
        # Logic here...
        message_bus.task_done()

def orchestrator():
    tasks = ["Check weather", "Find flights", "Book hotel"]
    for t in tasks:
        message_bus.put(t)
    message_bus.join()
    print("Orchestrator: All tasks complete!")

# Start the agent thread
threading.Thread(target=research_agent, daemon=True).start()
orchestrator()
```

---

## Phase 5: Interview Preparation

### Q1: "How do you handle 'Consensus' in a system with three different LLM agents giving three different answers?"
<details><summary><b>Answer</b></summary>
I would implement a <b>Mediator/Critic Pattern</b>. A fourth, higher-capability model (e.g., GPT-4o) acts as a judge, reviewing the three answers, checking them against the original constraints, and selecting the most accurate one or synthesizing a combined response.
</details>

### Q2: "What is the difference between Orchestration and Choreography in MAS?"
<details><summary><b>Answer</b></summary>
<b>Orchestration</b> is like a conductor: one central agent tells everyone what to do. <b>Choreography</b> is like a dance: agents follow local rules and react to each other's messages without a central leader. Choreography scales better but is much harder to debug.
</details>

---

## Phase 6: Summary Cheatsheet & Action Plan

### 📋 TL;DR
* **Independent Nodes:** Agents are separate entities.
* **Message Passing:** How they talk (JSON).
* **Fault Tolerance:** The system survives partial failure.
* **State:** Must be synchronized to avoid confusion.

### 📖 Industry Reads
1. **Classic:** [The Fallacies of Distributed Computing](https://en.wikipedia.org/wiki/Fallacies_of_distributed_computing) — Why network code fails.
2. **AI Specific:** [AutoGPT & BabyAGI](https://github.com/Significant-Gravitas/AutoGPT) — Early examples of agent loops.

### 🚀 Actionable Steps
1. **Design a Flow:** Draw a diagram of how a "Coding Agent" and a "Reviewer Agent" would pass messages back and forth.
2. **Research LangGraph:** Look at how LangChain handles agent state in a distributed-like way.
3. **Simulate Latency:** Write a script where one "agent" takes 5 seconds to respond—how does your main loop handle the wait?

### 🧭 Next Topic
> How do these agents talk to external servers? → [05_Client_Server_and_Communication.md](05_Client_Server_and_Communication.md)
