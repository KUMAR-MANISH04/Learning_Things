# Python for AI: Classes and State Management

## Phase 1: Core Foundations & Pre-requisites

* **Prerequisites:** Understanding of variables and functions.
* **Definition:** A **Class** is a blueprint for creating objects. An object is a data structure containing **State** (attributes/variables) and **Behavior** (methods/functions).
* **The Problem it Solves:** In AI agents, you need to maintain conversational memory, configuration settings, and API clients across multiple function calls. Passing 15 variables into every function is messy and error-prone.
* **The Solution:** We define classes to bundle the configuration, LLM client, and prompt templates into a single cohesive entity.
* **Real-World Example:** `BaseModel` from the `pydantic` library is a class we heavily rely on to ensure that the data an LLM outputs is strongly typed and valid JSON.

### Trade-off Table: State Management

| Approach | Example | Pros | Cons |
| :--- | :--- | :--- | :--- |
| **Global Variables** | `global memory` | Easy for beginners | Unsafe, impossible to run multiple agents |
| **Dictionaries** | `state = {"history": []}` | Flexible | No built-in validation or methods |
| **Classes (OOP)** | `class Agent:` | Clean encapsulation, reusable | Slight learning curve |

* **[Interactive Mini-Quiz]:** What special method is called automatically when you create a new instance of a class in Python? *(Answer: The `__init__` constructor method).*

---

## Phase 2: Anatomy & Internal Mechanisms

* **`class` keyword:** Used to define the blueprint.
* **`__init__(self)`:** The initializer. `self` refers to the specific object being created.
* **Attributes:** Variables bound to `self` (e.g., `self.api_key`).
* **Methods:** Functions defined inside the class that take `self` as the first parameter.

![Classes Flow](images/classes_flow.png)

* **[Interactive Flashcard]:** Why do we pass `self` as the first argument to class methods? *(Answer: Because Python automatically passes the instance itself so the method can access the object's specific state/attributes).*

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

* **At Scale:** In modern AI frameworks (like LangChain or LlamaIndex), almost everything is a class. You subclass base abstractions (like `BaseChatModel` or `BaseTool`) to create custom behavior.
* **Edge Cases & Bottlenecks:** State mutation. If multiple threads (or async calls) modify an object's state (like appending to a shared conversation history) simultaneously, it can lead to race conditions.
* **Anti-Patterns (What NOT to do):** 
  * "God Classes" that do everything (parsing, calling APIs, routing). Keep classes focused (Single Responsibility Principle).
  * Forgetting `self`. If you define `def update_memory():` instead of `def update_memory(self):` inside a class, it will crash.

---

## Phase 4: Practical Implementation

Here is an example of defining a specialized LLM Worker class. It showcases initialization, state encapsulation, and method execution.

```python
import logging

class SimpleAIAgent:
    \"\"\"
    A blueprint for a simple AI Agent that remembers its configuration
    and maintains a short history of interactions.
    \"\"\"
    
    # The __init__ method initializes the object's state
    def __init__(self, name: str, temperature: float = 0.7):
        self.name = name                 # Instance attribute
        self.temperature = temperature   # Instance attribute
        self.history = []                # State tracker
        logging.info(f"Agent '{self.name}' initialized.")

    def add_to_memory(self, user_input: str):
        \"\"\"Method to mutate the internal state (history).\"\"\"
        self.history.append({"role": "user", "content": user_input})
        logging.info(f"Memory updated. Current size: {len(self.history)}")

    def generate_response(self, prompt: str) -> str:
        \"\"\"Simulates calling an LLM API.\"\"\"
        self.add_to_memory(prompt)
        
        # In a real module, we would call openai.chat.completions.create(...) here.
        # We simulate the response for this basic example.
        response = f"I am {self.name}. I received your prompt: '{prompt}'"
        
        self.history.append({"role": "assistant", "content": response})
        return response

# --- Using the Class ---
if __name__ == "__main__":
    # Create an instance (object) of the class
    agent1 = SimpleAIAgent(name="DataExtractor", temperature=0.1)
    
    # Call a method on the object
    output = agent1.generate_response("Extract the invoice total.")
    print(output)
    # Output: I am DataExtractor. I received your prompt: 'Extract the invoice total.'
```

---

## Phase 5: Senior Engineering Interview Preparation

1. **Question:** *In Python, how do you enforce strict data validation when instantiating a configuration class for an LLM?*
   * **STAR Answer:** Standard Python classes don't enforce type hints at runtime. To ensure strict validation (e.g., ensuring `temperature` is exactly a float between 0 and 1), I would use `pydantic`. By subclassing `BaseModel`, Pydantic will automatically validate the inputs and raise a `ValidationError` if the data format is incorrect, preventing malformed API requests downstream.

2. **Question:** *What is the difference between a class attribute and an instance attribute?*
   * **STAR Answer:** A class attribute is defined outside the `__init__` method and is shared across all instances of the class. Modifying it affects all objects. An instance attribute is defined inside `__init__` using `self`. It is unique to that specific object. For agent architectures, context/memory should always be instance attributes to prevent cross-contamination between different user sessions.

3. **Question:** *Explain how inheritance might be used when building custom AI Tools.*
   * **STAR Answer:** AI Orchestrators often provide a `BaseTool` class. We use inheritance (`class MyCustomTool(BaseTool):`) to inherit the foundational logic (like execution wrappers and logging). We then override the `_run` method to implement our specific business logic, adhering to the framework's expected contract.

---

## Phase 6: Summary Cheatsheet, Action Plan & Deep-Dive

### The TL;DR Cheatsheet
* `class Name:` defines the blueprint.
* `__init__(self)` initializes the state.
* `self.variable` stores data inside the object.
* `instance.method()` triggers behavior.

### Industry Reads
* *Pydantic Documentation* - The industry standard for data validation via classes in AI.

### Actionable Steps
1. Take the `SimpleAIAgent` code snippet.
2. Add a method `clear_memory(self)` that empties the `self.history` list.
3. Test it by printing the `history` before and after calling the new method.

### Guiding Follow-up
*Now that we have state encapsulated in classes, would you like to explore how we define standalone Functions and map them as 'Tools' for LLMs to call?*
