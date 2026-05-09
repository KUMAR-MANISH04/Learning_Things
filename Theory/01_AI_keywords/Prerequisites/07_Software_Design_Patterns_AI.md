# 🛠️ Software Design Patterns for AI

> **Moving beyond simple chat loops. Using proven architectural patterns to build robust, predictable, and scalable agentic workflows.**

---

## Phase 1: Core Foundations & Pre-requisites

### Prerequisites
* **Basic Programming:** Knowledge of functions and control flow (if/else, loops).
* **AI Agent Basics:** Understanding the core "Think-Plan-Act" loop (see [01_Agents_Autonomous_Agents.md](../01_Agents_and_Action_The_Doing_Layer/01_Agents_Autonomous_Agents.md)).

### Definition
**Software Design Patterns** are reusable solutions to common problems in software design. In AI, these patterns help us structure how an LLM interacts with tools, other agents, and human users to ensure the system is **deterministic** where it needs to be and **flexible** where it counts.

### The Problem it Solves
* **Unpredictability:** "Agencies" of LLMs can easily go off-track or get stuck in loops.
* **Spaghetti Code:** Hardcoding every possible AI interaction makes the system impossible to maintain.
* **Lack of Control:** Developers need a way to "steer" the AI through specific steps without losing its reasoning power.

### The Solution
By applying patterns like **State Machines**, **Pipelines**, and **Router-Worker**, we can define clear "lanes" for the AI to operate in.

### Real-World Example — Legal Document Review
A pipeline pattern is used: 
1. **Agent 1 (Extractor):** Pulls key terms from a PDF.
2. **Agent 2 (Classifier):** Labels the terms (e.g., "Risk," "Entity").
3. **Agent 3 (Reviewer):** Flags potential legal issues based on labels.
Each step is a controlled stage in a larger workflow.

### Trade-off Table

| Pattern | Control | Flexibility | Complexity |
|---------|---------|-------------|------------|
| **Simple Loop** | Low | High | Low |
| **Pipeline** | High | Low | Medium |
| **State Machine** | Highest | Medium | High |
| **Multi-Agent (MAS)** | Low | Highest | Highest |

### 🧩 Mini-Quiz
> **Q:** Why is a "State Machine" better than a simple "While Loop" for a complex agent?
> <details><summary>Answer</summary>A State Machine defines exactly which transitions are allowed (e.g., an agent can't 'Ship Order' until it is in the 'Payment Confirmed' state). This prevents the AI from skipping critical steps.</details>

---

## Phase 2: Anatomy & Internal Mechanisms

### The Agent State Machine
Complex agents aren't just one big loop; they are systems that move through defined states.

![Agent State Machine](images/agent_state_machine.png)

### Key AI Design Patterns
* **Router Pattern:** A "Router" LLM looks at the user input and decides which specialized "Worker" agent should handle it (e.g., Code Specialist vs. Research Specialist).
* **Parallel Processing:** Running multiple LLM calls at once (e.g., summarizing 10 documents simultaneously) to save time.
* **Self-Correction (The Critic):** One LLM generates an answer, and a second "Critic" LLM reviews it for errors before showing it to the user.
* **Human-in-the-loop (HITL):** A pattern where the AI must stop and wait for a human "OK" before performing a high-risk action (like sending a wire transfer).

### 🃏 Flashcard
> **Front:** What is a "Pipeline" pattern in AI?
> <details><summary>Flip</summary>A linear sequence of steps where the output of one LLM call becomes the input for the next. It is used to break complex tasks into smaller, more reliable sub-tasks.</details>

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

### At Scale
* **Event-Driven Architecture:** Instead of the agent constantly checking for updates, it "subscribes" to events (e.g., "When a new email arrives, trigger the Analysis Agent").
* **Persistence (Check-pointing):** Saving the state of the agent after every step. If the system crashes, the agent can resume exactly where it left off.

### Edge Cases & Bottlenecks
* **State Explosion:** Having too many states in your machine makes it impossible to test.
* **Context Bleed:** Passing too much irrelevant information from Step 1 to Step 5 of a pipeline, causing the LLM to get confused.

### Anti-Patterns
* ❌ **The "God Agent":** Trying to make one single prompt handle 50 different tasks.
* ❌ **Infinite Feedback Loops:** Two agents critiquing each other forever without a "max retries" limit.
* ✅ **Short-Circuiting:** If a tool returns a definitive error, stop the workflow immediately rather than letting the LLM "hallucinate" a fix.

---

## Phase 4: Practical Implementation

### Simple Router Pattern (Pseudo-code)

```python
def router_agent(user_query):
    # LLM call to categorize the query
    category = llm.predict(f"Categorize this query: {user_query}. Options: [CODE, RESEARCH]")
    
    if category == "CODE":
        return coding_worker(user_query)
    elif category == "RESEARCH":
        return research_worker(user_query)
    else:
        return fallback_chat(user_query)

# This pattern ensures the 'Coding' agent never gets distracted 
# by 'Research' tasks, and vice versa.
```

---

## Phase 5: Interview Preparation

### Q1: "How would you design an agentic system that is 100% safe for financial transactions?"
<details><summary><b>Answer</b></summary>
I would use a <b>State Machine</b> with a <b>Human-in-the-loop (HITL)</b> pattern. The agent would move from 'Planning' -> 'Drafting Transaction' -> 'Awaiting Approval'. The transition to the 'Execution' state would be physically blocked by a required human signature or button click, ensuring the LLM can never trigger the transfer autonomously.
</details>

### Q2: "What is the 'Plan-and-Execute' pattern and why is it useful?"
<details><summary><b>Answer</b></summary>
In this pattern, the LLM first generates a full list of steps (The Plan) and then a separate loop executes them one by one. This is useful because it separates <b>reasoning</b> from <b>action</b>. If the plan looks wrong, the user can cancel it before any tools are even called.
</details>

---

## Phase 6: Summary Cheatsheet & Action Plan

### 📋 TL;DR
* **Router:** Directs traffic to specialists.
* **Pipeline:** Linear, step-by-step logic.
* **State Machine:** Strict rules on transitions.
* **Critic:** Double-checks work for quality.
* **HITL:** Safety first!

### 📖 Industry Reads
1. **Paper:** [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903) — The foundation of multi-step reasoning.
2. **Framework:** [LangGraph](https://python.langchain.com/docs/langgraph/) — The industry standard for building agent state machines.

### 🚀 Actionable Steps
1. **Map a Workflow:** Take a complex task (like "Planning a Wedding") and break it into a state machine diagram.
2. **Build a Router:** Write a simple Python script that uses `if/elif` to route user queries to different system prompts.
3. **Explore LangGraph:** Look at the "Introduction" tutorial to see how states are managed in code.

### 🧭 Next Topic
> Ready to see these patterns in action? → [01_Agents_Autonomous_Agents.md](../01_Agents_and_Action_The_Doing_Layer/01_Agents_Autonomous_Agents.md)
