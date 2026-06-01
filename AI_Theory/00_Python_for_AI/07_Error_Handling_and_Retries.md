# Python for AI: Error Handling & Retries

## Phase 1: Core Foundations & Pre-requisites

* **Prerequisites:** Python functions, Basic API knowledge.
* **Definition:** **Error Handling** is anticipating failures in your code and preventing total crashes by explicitly telling Python what to do when something goes wrong. **Retries** involve automatically attempting a failed operation again.
* **The Problem it Solves:** AI infrastructure is brittle. LLM providers (OpenAI, Anthropic) frequently experience outages, timeout under heavy load, or return `HTTP 429 Too Many Requests` (Rate Limits). If your script crashes every time the API blinks, your agent is useless.
* **The Solution:** We wrap our network calls and LLM parsing logic in `try...except` blocks. For transient network errors, we use retry logic with **Exponential Backoff** (waiting slightly longer between each retry to let the server recover).
* **Real-World Example:** You are processing 10,000 support tickets with an LLM. On ticket 4,050, the OpenAI API returns a 503 Gateway Timeout. Instead of crashing and losing all progress, the script waits 2 seconds, tries again, succeeds, and finishes the batch.

### Trade-off Table: Error Strategies

| Approach | Example | Pros | Cons |
| :--- | :--- | :--- | :--- |
| **Crash Fast** | No try/except | Exposes the exact bug immediately | Terrible for production uptime. |
| **Blanket Catch** | `except Exception:` | App never crashes | Swallows bugs silently, impossible to debug. |
| **Specific Catch + Retry** | `except RateLimitError:` | Highly resilient, self-healing | More complex code. |

* **[Interactive Mini-Quiz]:** What block can you add after a `try` and `except` to ensure code runs regardless of whether an error occurred or not (often used to close database connections)? *(Answer: `finally`)*.

---

## Phase 2: Anatomy & Internal Mechanisms

* **`try:`** The dangerous code (e.g., API calls) goes here.
* **`except SpecificError:`** What to do if `SpecificError` happens.
* **`raise:`** Manually triggering an error.
* **Exponential Backoff:** A strategy where the wait time increases exponentially (e.g., wait 1s -> retry -> wait 2s -> retry -> wait 4s -> fail).

![Error Handling Flow](images/error_flow.png)

* **[Interactive Flashcard]:** Why shouldn't you immediately retry an API call after receiving a 429 Rate Limit error? *(Answer: Because the server is already overwhelmed. Hammering it immediately will just result in another 429 or a permanent IP ban).*

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

* **At Scale:** Enterprise AI relies on dedicated retry libraries like `tenacity` (Python) to abstract away complex backoff math. Fallback routing is also used: if OpenAI fails 3 times, the `except` block automatically reroutes the prompt to an Anthropic model.
* **Edge Cases & Bottlenecks:** Infinite Retry Loops. If you don't set a `max_attempts` cap on your retry logic, a permanent error (like an invalid API key) will cause your agent to retry forever, locking up the system and potentially racking up cloud compute costs.
* **Anti-Patterns (What NOT to do):** 
  * Retrying Non-Transient Errors. You should retry network timeouts (500, 502, 503). You should **never** retry a 401 Unauthorized or a 400 Bad Request, because doing the exact same thing again will never fix a bad password or a malformed payload.

---

## Phase 4: Practical Implementation

Here is how you write production-grade, resilient API calls using the `tenacity` library (which is widely used inside LangChain and LlamaIndex).

```python
import time
import logging
# In production, you would 'pip install tenacity'
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

logging.basicConfig(level=logging.INFO)

class RateLimitError(Exception):
    \"\"\"Custom exception simulating an API Rate Limit.\"\"\"
    pass

# We configure the decorator to:
# 1. Only retry on RateLimitError
# 2. Stop after 3 attempts
# 3. Wait exponentially: 2s, 4s, 8s...
@retry(
    retry=retry_if_exception_type(RateLimitError),
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=2, min=2, max=10)
)
def call_llm_with_resilience():
    \"\"\"Simulates a brittle API call.\"\"\"
    logging.info("Attempting to call LLM API...")
    
    # Simulate a random failure
    timestamp = int(time.time())
    if timestamp % 2 == 0:
        logging.warning("API Server Overloaded!")
        raise RateLimitError("HTTP 429 Too Many Requests")
        
    logging.info("Success! LLM responded.")
    return "AI Data"

if __name__ == "__main__":
    try:
        # The tenacity decorator handles the while loops and sleeps automatically
        result = call_llm_with_resilience()
        print(result)
    except Exception as e:
        # This triggers if we exhaust all 3 retries
        logging.error(f"Operation failed permanently after retries: {e}")
```

---

## Phase 5: Senior Engineering Interview Preparation

1. **Question:** *Your AI orchestration agent queries a vector database, gets a context chunk, and passes it to an LLM. The LLM API is experiencing a 10% packet drop rate resulting in timeouts. How do you architect this to ensure 99.9% reliability?*
   * **STAR Answer:** I would implement a Circuit Breaker pattern wrapped with Exponential Backoff using the `tenacity` library. If the LLM throws a `TimeoutError`, I'd retry up to 3 times with a jittered exponential backoff. If it fails 3 times, the circuit breaker opens, and I implement a fallback strategy in the `except` block to route the query to a secondary, cheaper LLM provider (like routing from GPT-4 to Azure OpenAI or Claude) to ensure the user still gets a response.

2. **Question:** *What is "Jitter" in the context of Exponential Backoff, and why is it crucial for massive Multi-Agent architectures?*
   * **STAR Answer:** Jitter is the addition of a small, random amount of time to the backoff duration. If 1,000 agents get rate-limited at the exact same millisecond, standard backoff will make all 1,000 agents retry exactly 2 seconds later, causing another synchronized massive spike (the "Thundering Herd" problem). Jitter ensures they retry at 2.1s, 2.4s, 2.0s, spreading the load and allowing the server to process the backlog smoothly.

---

## Phase 6: Summary Cheatsheet, Action Plan & Deep-Dive

### The TL;DR Cheatsheet
* `try:` -> Execute dangerous code.
* `except TimeoutError:` -> Handle specific transient bugs.
* `except Exception as e:` -> Last resort fallback.
* `tenacity` -> The gold-standard library for retries in Python AI.

### Industry Reads
* *AWS Architecture Blog: Timeouts, retries, and backoff with jitter*.

### Actionable Steps
1. Write a standard `try...except` block in a new python file.
2. Inside `try`, attempt to divide `10 / 0`.
3. In the `except ZeroDivisionError`, print a friendly warning message instead of letting the script crash.
