# 🛠️ Function Calling Basics

> **The foundational concept of turning an AI's "brain" into a system that can trigger "actions" in the real world.**

---

## Phase 1: Core Foundations & Pre-requisites

### Prerequisites
* **LLM Knowledge:** Understanding prompts and responses (see [01_LLMs_and_Prompt_Engineering.md](01_LLMs_and_Prompt_Engineering.md)).
* **API Knowledge:** Understanding JSON and Request/Response (see [02_API_Basics.md](02_02_API_Basics.md)).

### Definition
**Function Calling** is a technique where an LLM is trained to output a **structured JSON object** instead of plain text when it detects that a user's request requires an external tool or action.

### The Problem it Solves
* **The "Black Box" Problem:** LLMs are isolated. They can't check your database, book a flight, or turn off a smart light by themselves.
* **The "Unreliable Formatting" Problem:** If you just ask an LLM to "output JSON," it might add conversational filler like "Sure, here is your JSON:". Function calling forces the model to output *only* the structured data.

### The Solution
We provide the LLM with a **Tool Definition** (a JSON Schema). When the user asks a relevant question, the LLM says: *"I don't have the answer, but I know how to call the `get_weather` function with `city='London'` to find out."*

### Real-World Example — Smart Home Assistant
**User:** "Turn off the kitchen lights."
**LLM Output:** `{"name": "set_device_state", "arguments": {"device": "kitchen_light", "state": "off"}}`
**Result:** Your app receives this JSON, calls the light API, and the lights turn off.

### Trade-off Table

| Method | Control | Ease of Use | Reliability |
|--------|---------|-------------|-------------|
| **Manual Parsing (Regex)** | Low | High | Low |
| **JSON Mode** | Medium | Medium | Medium |
| **Native Function Calling** | Highest | Medium | Highest |

### 🧩 Mini-Quiz
> **Q:** Does the LLM execute the code itself?
> <details><summary>Answer</summary>No! The LLM only generates the <b>intent</b>. Your application code is responsible for reading that intent and running the actual function.</details>

---

## Phase 2: Anatomy & Internal Mechanisms

### The Function Calling Loop
This is a multi-step conversation between the User, your App, and the LLM.

![Function Calling Loop](images/function_calling_loop.png)

1. **User asks a question.**
2. **App sends question + Tool Definitions** to the LLM.
3. **LLM returns a Tool Call** (JSON).
4. **App executes the tool** locally or via API.
5. **App sends Tool Result** back to the LLM.
6. **LLM generates final answer** for the User.

### 🃏 Flashcard
> **Front:** What is the most important part of a Tool Definition?
> <details><summary>Flip</summary>The <b>Description</b>. The LLM uses the description to decide <i>when</i> to use the tool. If the description is vague, the model will fail to call it.</details>

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

### At Scale
Enterprise systems use **Tool Discovery**. Instead of sending 100 tools to the LLM (which is expensive), they use a vector database to find the top 5 most relevant tools for the user's specific query.

### Edge Cases & Bottlenecks
* **Hallucinated Arguments:** The model might try to use a parameter that doesn't exist.
* **Infinite Loops:** If the tool result is confusing, the LLM might keep calling the same tool over and over.

### Anti-Patterns
* ❌ **Ignoring Errors:** If a tool fails, you must send the error message back to the LLM so it can explain the failure to the user.
* ❌ **Too Many Required Fields:** Making every parameter mandatory makes the model's job harder. Use optional fields where possible.

---

## Phase 4: Practical Implementation

### The "Contract" (Tool Definition)

```json
{
  "name": "send_email",
  "description": "Sends an email to a recipient with a subject and body.",
  "parameters": {
    "type": "object",
    "properties": {
      "to": {"type": "string", "description": "Email address of the recipient"},
      "subject": {"type": "string"},
      "body": {"type": "string"}
    },
    "required": ["to", "body"]
  }
}
```

### Catching the Intent (Python Pseudo-code)

```python
# 1. Send definitions to LLM
# 2. Get response
msg = response.choices[0].message

if msg.tool_calls:
    for call in msg.tool_calls:
        # Extract the 'intent'
        fn_name = call.function.name
        args = json.loads(call.function.arguments)
        
        # YOUR CODE takes over here:
        if fn_name == "send_email":
            send_real_email(args['to'], args['body'])
```

---

## Phase 5: Interview Preparation

### Q1: "Why is 'Function Calling' considered more secure than 'Plain Text' commands?"
<details><summary><b>Answer</b></summary>
Because it uses a structured <b>Schema</b>. In plain text, a model might say "Delete all files," which is hard to parse safely. With Function Calling, the model can only request actions defined in your schema, and your backend can validate those arguments (e.g., checking if the user has permission to delete that specific file) before any code is executed.
</details>

---

## Phase 6: Summary Cheatsheet & Action Plan

### 📋 TL;DR
* **LLM = Brain.** **Function = Hands.**
* **JSON Schema:** The rulebook for the AI.
* **Multi-Turn:** It takes two trips to the LLM to get a tool-informed answer.
* **Descriptions Matter:** Write them clearly!

### 📖 Industry Reads
1. **Docs:** [OpenAI Tools & Functions](https://platform.openai.com/docs/guides/function-calling)
2. **Blog:** [The Rise of AI Agents](https://blog.langchain.dev/agents/) — How function calling leads to autonomous agents.

### 🚀 Actionable Steps
1. **Write a Schema:** Create a JSON schema for a "Google Search" tool.
2. **Trace the Loop:** Draw the 6-step loop on paper for a "Pizza Ordering" bot.
3. **Explore the Next Level:** See how this scales in the main module.

### 🧭 Next Topic
> Ready for the deep dive? → [04_Function_Calling_Tool_Use.md](../01_Agents_and_Action_The_Doing_Layer/04_Function_Calling_Tool_Use.md)
