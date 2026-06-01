# Python for AI: Interview & Troubleshooting Deep-Dive

## 1. Tricky Senior-Level Interview Questions (Python & AI)

These questions focus on the intersection of Python architecture and AI engineering. They test your ability to build production-grade systems, not just run scripts.

### Q1: The Memory Leak in the Agent
**Question:** *You deploy a LangChain agent using a custom Python class. Over 24 hours, the server runs out of memory (OOM). What is the root cause, and how do you fix it?*
**Analysis & Answer:** 
* **The Trap:** Beginners often define conversation history as a Class Attribute (`history = []` at the class level) instead of an Instance Attribute (`self.history = []` inside `__init__`). 
* **The Root Cause:** Because it's a class attribute, every single user session appends to the *same* global list. This not only leaks memory infinitely, but it also leaks User A's data into User B's context (a massive security breach). 
* **The Fix:** Ensure all state is bound to `self` in the `__init__` constructor.

### Q2: The Unpredictable JSON Tool
**Question:** *Your agent uses a tool `def query_db(query: str):`. Sometimes it works, but sometimes the LLM passes `{"query": "SELECT *", "limit": 10}`. Why is it hallucinating the `limit` argument, and how do you fix it?*
**Analysis & Answer:** 
* **The Trap:** The LLM is guessing based on general knowledge because your tool definition is weak.
* **The Root Cause:** The function signature `def query_db(query: str):` lacks comprehensive typing and docstrings.
* **The Fix:** Redefine the signature strictly: `def query_db(query: str, limit: int = 5) -> str:`. Use Pydantic to enforce strict validation. If the LLM passes an argument that isn't in the schema, Pydantic throws a `ValidationError` which can be caught and fed back to the LLM to self-correct.

### Q3: The Blocking Network Call
**Question:** *You have a fast FastAPI server. When you add a new endpoint that calls an LLM (`response = requests.post(...)`), the entire server freezes and cannot handle other users for 5 seconds. Why?*
**Analysis & Answer:** 
* **The Trap:** Python's single-threaded nature combined with synchronous I/O.
* **The Root Cause:** `requests.post` is synchronous and blocking. It halts the entire thread while waiting for the LLM API to respond.
* **The Fix:** Switch to asynchronous I/O. Use `async def` for the endpoint and `aiohttp` or `httpx` for the API call (`response = await httpx.post(...)`). This releases the event loop, allowing the server to process other requests while waiting.

---

## 2. Troubleshooting & Deep-Dive Analysis

When building AI apps in Python, you will encounter these specific difficulties. Here is the framework to overcome them.

### Difficulty 1: "The LLM keeps ignoring my tool"
* **Symptoms:** The agent generates natural language instead of triggering the function call JSON.
* **Deep-Dive Analysis:** 
  * The LLM relies *entirely* on the tool's docstring to determine relevance. If the docstring says "Queries data", it is too vague. 
* **Action to Overcome:** 
  * Rewrite the docstring to be highly specific: `"Use this tool ONLY when you need to fetch the user's account balance."`
  * Add examples of the required input inside the docstring.

### Difficulty 2: "JSONDecodeError: Expecting value"
* **Symptoms:** Your Python script crashes violently at `json.loads(response)`.
* **Deep-Dive Analysis:** 
  * The LLM returned text before or after the JSON (e.g., "Here is your data: `{"a": 1}`"). `json.loads` requires a pure string representation of a JSON object.
* **Action to Overcome:** 
  * **Level 1:** Use `.strip()` and basic string slicing to remove markdown backticks.
  * **Level 2:** Use a library like `json-repair`.
  * **Level 3 (Enterprise):** Prompt the LLM strictly with: `Output ONLY valid JSON. Do not include markdown formatting or conversational filler.` and enforce it using OpenAI's `response_format={ "type": "json_object" }`.

### Difficulty 3: "ImportError: cannot import name 'Agent' from partially initialized module"
* **Symptoms:** You try to run your script and it crashes immediately with a circular import error.
* **Deep-Dive Analysis:** 
  * `agent.py` imports `tools.py`, and `tools.py` imports `agent.py`. Python gets stuck in a loop during the initialization phase.
* **Action to Overcome:** 
  * Refactor your architecture. Create a third file (e.g., `types.py` or `config.py`) that holds the shared data, and have both `agent.py` and `tools.py` import from there.
  * Alternatively, move the import statement *inside* the function that needs it, rather than at the top of the file (though this is considered a hack).

---

## 3. The "STAR" Troubleshooting Mindset for Interviews

When an interviewer asks you about a difficult bug you faced, use this structure:

* **Situation:** "I was building a multi-agent LangGraph system in Python..."
* **Task:** "I needed to pass a complex Pydantic configuration object between the agents..."
* **Action:** "I encountered serialization errors because the framework required JSON-serializable inputs. I conducted a deep dive and implemented a `.model_dump_json()` method on our classes to ensure safe state transfer..."
* **Result:** "This eliminated 100% of the serialization crashes and allowed us to scale the agent network horizontally."
