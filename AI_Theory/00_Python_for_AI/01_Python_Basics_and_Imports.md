# Python for AI: Basics, Imports, and Environment

## Phase 1: Core Foundations & Pre-requisites

* **Prerequisites:** Basic understanding of programming concepts (variables, loops).
* **Definition:** Python is a dynamically-typed, interpreted language. In AI, mastering the module and `import` system is critical because modern AI involves composing hundreds of external libraries (e.g., `requests`, `openai`, `pydantic`).
* **The Problem it Solves:** Managing dependencies and large codebases. Without a modular import system, building complex AI orchestrated systems (like LangGraph) would be an unmaintainable single-file monolith.
* **The Solution:** Python organizes code into modules (`.py` files) and packages (directories with `__init__.py`). You use `import` to bring these tools into your namespace.
* **Real-World Example:** In an AI agent, you don't write HTTP request code from scratch; you `import requests`. You don't write vector math from scratch; you `import numpy`.

### Trade-off Table: Import Styles

| Import Style | Example | Pros | Cons |
| :--- | :--- | :--- | :--- |
| **Absolute Import** | `import os` | Clean namespace (`os.environ`) | Requires typing prefix |
| **Specific Import** | `from openai import OpenAI` | Less typing (`OpenAI()`) | Potential name collisions |
| **Wildcard Import** | `from math import *` | Fast prototyping | **Anti-pattern:** namespace pollution |

* **[Interactive Mini-Quiz]:** If you have a file `utils.py` with a function `clean_text()`, how do you import it into `main.py` located in the same directory? *(Answer: `from utils import clean_text`)*

---

## Phase 2: Anatomy & Internal Mechanisms

* When you run `import my_module`, Python:
  1. Checks `sys.modules` to see if it's already loaded.
  2. Compiles the module to bytecode (`.pyc`).
  3. Executes the module's code from top to bottom.
  4. Binds the resulting objects to the namespace.

![Python Import Flow](images/imports_flow.png)

* **[Interactive Flashcard]:** What is the `sys.path` list? *(Answer: The list of directories Python searches to find the module you're trying to import.)*

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

* **At Scale:** In enterprise AI, dependencies are strictly pinned in `requirements.txt` or `pyproject.toml` to ensure deterministic agent behavior. Virtual environments (`venv`, `conda`) are mandatory to isolate packages.
* **Edge Cases & Bottlenecks:** Circular imports! If `agent.py` imports `tools.py` and `tools.py` imports `agent.py`, Python will throw an `ImportError`. 
* **Anti-Patterns (What NOT to do):** 
  * Avoid `import *`. It makes tracing where a function came from impossible.
  * Avoid placing heavy computation at the module level (root indentation). It runs immediately upon import, slowing down application startup.

---

## Phase 4: Practical Implementation

Here is a highly optimized snippet showing environment management and essential imports used across our AI modules.

```python
# standard library imports first
import os
import sys
import json
import logging

# Third-party library imports second
import requests
from dotenv import load_dotenv # Used for loading API keys securely

# Configure basic logging for our AI module
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def initialize_environment():
    \"\"\"
    Loads environment variables and verifies critical API keys.
    This is standard practice before instantiating any LLM client.
    \"\"\"
    # Load variables from .env file into os.environ
    load_dotenv()
    
    # Retrieve the API key
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        logging.error("OPENAI_API_KEY is missing! The agent cannot start.")
        sys.exit(1) # Gracefully exit with error code
        
    logging.info("Environment initialized successfully.")
    return api_key

# Ensure code only runs when executed directly, NOT when imported
if __name__ == "__main__":
    key = initialize_environment()
    # Output: INFO: Environment initialized successfully.
```

---

## Phase 5: Senior Engineering Interview Preparation

1. **Question:** *How does Python's Global Interpreter Lock (GIL) impact multithreading when dealing with concurrent API calls to an LLM provider?*
   * **STAR Answer:** The GIL prevents multiple native threads from executing Python bytecodes at once. However, for I/O-bound tasks like calling OpenAI's API, the GIL is released while waiting for the network response. Therefore, Python multithreading (or `asyncio`) is highly effective for fanning out parallel LLM queries, even with the GIL present.

2. **Question:** *You deploy an AI agent, and it crashes with a `ModuleNotFoundError` in production, but it works perfectly on your local machine. Why?*
   * **STAR Answer:** The situation indicates a drift between the local environment and production. I would check if the `requirements.txt` is updated, ensure the Docker container actually ran `pip install`, and verify that the `PYTHONPATH` includes the custom directories. I'd fix it by strict dependency pinning and standardizing the build process.

3. **Question:** *What is the difference between `__init__.py` and `__main__.py` in a package?*
   * **STAR Answer:** `__init__.py` marks a directory as a Python package and runs when the package is imported, often used to expose a public API. `__main__.py` executes when the package is run as a script using the `-m` flag (e.g., `python -m my_agent`).

---

## Phase 6: Summary Cheatsheet, Action Plan & Deep-Dive

### The TL;DR Cheatsheet
* `import module` -> use `module.function()`.
* `from module import function` -> use `function()`.
* `os.getenv()` -> Retrieve API keys securely.
* `if __name__ == "__main__":` -> Prevents code from running on import.

### Industry Reads
* *PEP 8 – Style Guide for Python Code* (Specifically the section on Imports).

### Actionable Steps
1. Create a `main.py` and a `tools.py`.
2. Write a `greet()` function in `tools.py`.
3. Import and execute `greet()` inside `main.py`.

### Guiding Follow-up
*Would you like to dive into how we encapsulate state and configuration using Classes in Python?*
