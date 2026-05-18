# Python for AI: Functions and Tool Calling

## Phase 1: Core Foundations & Pre-requisites

* **Prerequisites:** Basic knowledge of variables and basic Python syntax.
* **Definition:** A **Function** is a reusable block of code that performs a single task. In AI and Agentic frameworks, functions are often referred to as **Tools** when they are exposed to an LLM.
* **The Problem it Solves:** LLMs are text generators; they cannot natively search the web, calculate math, or query a database. We must give them "hands" to interact with the outside world.
* **The Solution:** We write standard Python functions (Tools), define exactly what they do using **Type Hints** and **Docstrings**, and pass these definitions to the LLM. The LLM then tells *us* to execute the function on its behalf.
* **Real-World Example:** An AI agent needs to know the current weather. It asks the orchestrator to call the `get_weather(location: str)` function, receives the JSON output, and uses that data to formulate a natural language response.

### Trade-off Table: Function Definitions

| Approach | Example | Pros | Cons |
| :--- | :--- | :--- | :--- |
| **Untyped Function** | `def add(a, b):` | Fast to write | LLM has no idea what `a` and `b` are. Will hallucinate. |
| **Typed + Docstring** | `def add(a: int, b: int) -> int:` | Perfect for LLMs. Auto-generates schemas. | Requires writing strict definitions. |

* **[Interactive Mini-Quiz]:** What do we call the process where an LLM returns a JSON object specifying the name of a function and the arguments to pass to it? *(Answer: Function Calling or Tool Calling).*

---

## Phase 2: Anatomy & Internal Mechanisms

* **`def` keyword:** Defines the function block.
* **Type Hints:** (`variable: type`) Tells humans, IDEs, and LLMs what data type is expected.
* **Docstrings:** (`\"\"\" ... \"\"\"`) The description of the function. **Crucially, the LLM reads this to decide if it should use the tool!**
* **Decorators:** (e.g., `@tool`) A wrapper that transforms a standard Python function into a format consumable by frameworks like LangChain.

![Functions and Tools Flow](images/functions_flow.png)

* **[Interactive Flashcard]:** If an LLM calls a tool but provides a string instead of the required integer, where does it crash? *(Answer: During the parsing/execution phase, usually caught by Pydantic before the function even runs).*

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

* **At Scale:** Enterprise AI applications use asynchronous functions (`async def`) so that while one function is waiting for a database response, the server can handle other requests. 
* **Edge Cases & Bottlenecks:** Vague Docstrings. If your docstring is "Gets data", the LLM won't know *what* data it gets or *when* to use it, leading to incorrect tool choices.
* **Anti-Patterns (What NOT to do):** 
  * Returning massive, unstructured strings. Tools should return clean, structured JSON or concise summaries so the LLM context window doesn't get overwhelmed.
  * Throwing raw Exceptions to the LLM. You should catch errors inside the function and return a friendly error string (e.g., `"Error: Database timeout. Please try again."`) so the LLM can reason about the failure.

---

## Phase 4: Practical Implementation

Here is how we define a function perfectly formatted for an LLM to use as a tool.

```python
import json

# The decorator is hypothetical here, but mimics frameworks like LangChain (@tool)
def api_tool(func):
    \"\"\"Decorator that marks a function as an AI Tool.\"\"\"
    func.is_tool = True
    return func

@api_tool
def get_stock_price(ticker_symbol: str) -> str:
    \"\"\"
    Fetches the current stock price for a given company ticker symbol.
    
    Args:
        ticker_symbol (str): The stock ticker (e.g., 'AAPL', 'MSFT', 'GOOG').
        
    Returns:
        str: A JSON string containing the current price and currency.
    \"\"\"
    # In a real app, this would use `requests` to call a financial API.
    # We are simulating a response.
    
    # 1. Input validation
    if not isinstance(ticker_symbol, str):
        return json.dumps({"error": "ticker_symbol must be a string"})
        
    symbol = ticker_symbol.upper()
    
    # 2. Logic execution
    mock_db = {
        "AAPL": 150.25,
        "MSFT": 310.50
    }
    
    price = mock_db.get(symbol)
    
    # 3. Output formatting (Return JSON strings for LLMs)
    if price:
        return json.dumps({"symbol": symbol, "price": price, "currency": "USD"})
    else:
        return json.dumps({"error": f"Symbol {symbol} not found."})

# --- Simulating Tool Execution ---
if __name__ == "__main__":
    # If the LLM outputted: {"name": "get_stock_price", "arguments": {"ticker_symbol": "AAPL"}}
    result = get_stock_price("AAPL")
    print(result)
    # Output: {"symbol": "AAPL", "price": 150.25, "currency": "USD"}
```

---

## Phase 5: Senior Engineering Interview Preparation

1. **Question:** *When defining tools for an Agent, why are Python Type Hints (`: str`, `-> int`) so critical?*
   * **STAR Answer:** Orchestration frameworks use Python's `inspect` module and Pydantic to inspect the function signature. They convert the Type Hints and Docstrings into a JSON Schema. This JSON Schema is sent to the LLM via the API payload. If types are missing, the LLM lacks the strict schema required to generate valid JSON arguments, leading to hallucinated inputs.

2. **Question:** *How do you handle a scenario where a tool execution takes 30 seconds (like a complex SQL query) and causes the LLM API call to timeout?*
   * **STAR Answer:** I would decouple the process. Instead of a synchronous tool call, I would implement asynchronous functions (`async def`). The initial tool call would submit a job to a background queue (like Celery) and return a `job_id`. The agent can then use a secondary tool, `check_job_status(job_id)`, to poll for completion without keeping the network socket open indefinitely.

3. **Question:** *What is the purpose of Python decorators in AI orchestration?*
   * **STAR Answer:** Decorators dynamically alter a function's behavior. In AI, a decorator like `@tool` wraps the underlying function with telemetry, error boundary catching, and schema generation logic. It abstracts away the boilerplate of converting a function into an LLM-compatible format.

---

## Phase 6: Summary Cheatsheet, Action Plan & Deep-Dive

### The TL;DR Cheatsheet
* `def func(arg: type) -> type:` -> Strict typed signature.
* `\"\"\"Docstring\"\"\"` -> Becomes the instruction prompt for the LLM.
* Return `JSON` -> LLMs parse JSON much better than raw text.

### Industry Reads
* *OpenAI Function Calling Guide* - Explains how docstrings map to schemas.

### Actionable Steps
1. Write a function called `calculate_tax`.
2. Add strict type hints (e.g., `amount: float`, `rate: float`).
3. Write a comprehensive docstring explaining *when* an AI should use it.

### Guiding Follow-up
*Would you like to move into how we parse and manage the JSON structures that LLMs generate and APIs consume?*
