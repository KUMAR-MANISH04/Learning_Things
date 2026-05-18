# Python for AI: Async Python and Streaming

## Phase 1: Core Foundations & Pre-requisites

* **Prerequisites:** Python functions, basic understanding of APIs.
* **Definition:** **Asynchronous Programming** (`async`/`await`) allows a single Python thread to handle multiple network requests concurrently. **Streaming** uses generators (`yield`) to process data chunk-by-chunk as it arrives over the network.
* **The Problem it Solves:** LLM API calls are slow. If it takes 5 seconds for OpenAI to generate a response, a synchronous Python script will completely freeze for 5 seconds. If you have 10 users, the 10th user waits 50 seconds. Furthermore, users hate staring at blank loading screens.
* **The Solution:** We use `async def` and `await` to release the thread while waiting for the LLM API, allowing the server to handle other users. We use token streaming to display the AI's response word-by-word, drastically improving Perceived Latency.
* **Real-World Example:** ChatGPT's typewriter effect. It doesn't wait for the whole paragraph to finish before displaying it; it streams the tokens asynchronously.

### Trade-off Table: Execution Models

| Approach | Latency / User Experience | Pros | Cons |
| :--- | :--- | :--- | :--- |
| **Synchronous** | High (blocking) | Easiest to write and debug | Horrible scalability, UI freezes |
| **Multithreading** | Medium | Good for CPU-bound tasks | GIL limitations, race conditions |
| **Async / Await** | Very Low (Non-blocking) | Massive concurrency for I/O tasks | "Color of functions" (async functions can only be called by other async functions) |

* **[Interactive Mini-Quiz]:** What keyword must you put in front of a function call if the function was defined with `async def`? *(Answer: `await`)*.

---

## Phase 2: Anatomy & Internal Mechanisms

* **`async def`:** Declares an asynchronous coroutine.
* **`await`:** Pauses the execution of the current coroutine until the network/I/O task is finished, yielding control back to the Event Loop.
* **Event Loop:** The engine (often `asyncio.run()`) that schedules and runs asynchronous tasks.
* **Generators (`yield`):** Instead of `return`, a function can `yield` a value, pausing its state and resuming when the next value is requested.

![Async Execution Flow](images/async_flow.png)

* **[Interactive Flashcard]:** Can you use `requests.post()` inside an `async def` function to achieve concurrency? *(Answer: NO! `requests` is strictly synchronous and will block the event loop. You must use an async HTTP client like `aiohttp` or `httpx`).*

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

* **At Scale:** High-throughput systems (like batch processing 100,000 documents through GraphRAG) rely entirely on `asyncio.gather()` to execute thousands of LLM calls concurrently, drastically reducing pipeline runtime.
* **Edge Cases & Bottlenecks:** "Blocking the Event Loop." If you put a heavy mathematical computation (CPU-bound) inside an async function without offloading it to a separate thread pool, it will block all other concurrent network requests.
* **Anti-Patterns (What NOT to do):** 
  * Mixing `sync` and `async` incorrectly. You cannot simply call an `async` function from a normal synchronous function without using the event loop runner.

---

## Phase 4: Practical Implementation

Here is an example showing how to fetch data concurrently, representing a "Fan-out" RAG query.

```python
import asyncio
import time
import random

# Notice the 'async def'
async def mock_llm_call(prompt: str, delay: int) -> str:
    \"\"\"Simulates calling an LLM API which takes some time.\"\"\"
    print(f"Started processing: {prompt}")
    
    # asyncio.sleep simulates waiting for the network.
    # The 'await' keyword releases the thread to do other work!
    await asyncio.sleep(delay) 
    
    print(f"Finished processing: {prompt}")
    return f"Response to {prompt}"

async def main():
    start_time = time.time()
    
    # We create three concurrent tasks.
    # Without async, this would take 2 + 3 + 1 = 6 seconds.
    task1 = mock_llm_call("Query DB", 2)
    task2 = mock_llm_call("Summarize Document", 3)
    task3 = mock_llm_call("Translate text", 1)
    
    # asyncio.gather runs them all in parallel!
    results = await asyncio.gather(task1, task2, task3)
    
    end_time = time.time()
    print(f"\\nAll tasks completed in {end_time - start_time:.2f} seconds")
    print("Results:", results)

# We must use asyncio.run to start the event loop
if __name__ == "__main__":
    asyncio.run(main())
```

---

## Phase 5: Senior Engineering Interview Preparation

1. **Question:** *You need to implement a streaming UI for an AI agent. How do you yield tokens from an OpenAI asynchronous call in Python?*
   * **STAR Answer:** I would use the `AsyncOpenAI` client. I would set `stream=True` in the API call. I would iterate over the response using an `async for` loop (`async for chunk in response:`), and `yield` the `chunk.choices[0].delta.content` back to the client via Server-Sent Events (SSE) or WebSockets.

2. **Question:** *Your FastAPI server uses `async def` endpoints, but under high load, latency spikes and the server becomes unresponsive. Profiling shows the CPU is at 100%. What went wrong?*
   * **STAR Answer:** The event loop is being blocked by a CPU-bound task. Someone likely placed synchronous, heavy logic (like large JSON parsing, regex, or a standard `requests.get` call) inside the `async def` endpoint. Because the event loop runs on a single thread, blocking it prevents any other async I/O tasks from executing. I would fix this by offloading the CPU-bound task to a ThreadPool using `asyncio.to_thread()`.

---

## Phase 6: Summary Cheatsheet, Action Plan & Deep-Dive

### The TL;DR Cheatsheet
* `async def` -> Define an async function.
* `await network_call()` -> Wait for I/O without freezing the app.
* `asyncio.gather(t1, t2)` -> Run multiple async tasks simultaneously.
* `asyncio.run(main())` -> The entry point for an async script.
* `yield token` -> Used in generator functions to stream data.

### Industry Reads
* *FastAPI Documentation on Concurrency and async / await*.

### Actionable Steps
1. Take the snippet above.
2. Change one of the `mock_llm_call` delays to 10 seconds.
3. Run it and observe how the 1-second and 3-second tasks still finish immediately, proving the thread isn't blocked.

### Guiding Follow-up
*We now have fast, concurrent API calls. But what happens when the API server goes down or rate-limits us? Would you like to explore Error Handling and Exponential Backoff?*
