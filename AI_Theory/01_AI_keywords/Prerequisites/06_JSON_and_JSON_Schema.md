# 📄 JSON & JSON Schema

> **The "Legal Contract" of data. Ensuring that AI Agents and software systems speak the same structured language without errors.**

---

## Phase 1: Core Foundations & Pre-requisites

### Prerequisites
* **Basic Programming:** Understanding of data types (strings, integers, booleans, arrays).
* **API Basics:** Familiarity with JSON payloads (see [02_API_Basics.md](02_API_Basics.md)).

### Definition
**JSON (JavaScript Object Notation)** is a lightweight format for storing and transporting data. **JSON Schema** is a vocabulary that allows you to **annotate and validate** JSON documents. It defines the "rules" (types, required fields, formats) that a JSON object must follow.

### The Problem it Solves
* **Unpredictable AI Output:** LLMs are text-based. If you ask for a "date," one model might say "2024-01-01" and another might say "Jan 1st." JSON Schema forces the model to follow a specific format.
* **Type Errors:** Code might crash if it expects a number but the AI sends a string.
* **Missing Data:** An API might fail if a "required" field (like `user_id`) is missing.

### The Solution
By providing the LLM with a **JSON Schema** for a tool's parameters, we give it a strict template to fill. If the model's output doesn't match the schema, the system can reject it before it causes a crash.

### Real-World Example — Shipping API
A shipping tool requires a JSON object with a `weight_kg` (number) and a `destination_zip` (string). The JSON Schema ensures the LLM doesn't send "five pounds" for the weight or an integer for the zip code.

### Trade-off Table

| Feature | Raw JSON | JSON Schema | TypeScript / Pydantic |
|---------|----------|-------------|-----------------------|
| **Validation** | No | Yes (Runtime) | Yes (Build-time) |
| **Portability** | Universal | Universal | Language-specific |
| **Complexity** | Lowest | Medium | High |
| **AI Friendly** | Yes | **Highest (Native for Tool Use)** | No (Needs conversion) |

### 🧩 Mini-Quiz
> **Q:** What happens if an LLM sends a JSON object that is missing a "required" field defined in the schema?
> <details><summary>Answer</summary>The validation step in your application code will fail. You should then send the error message back to the LLM so it can try again with the correct fields.</details>

---

## Phase 2: Anatomy & Internal Mechanisms

### Schema Structure
A JSON Schema is itself a JSON object that describes other JSON objects.

![JSON Schema Structure](images/json_schema.png)

### Key Keywords in a Schema
* **`type`:** Defines the data type (`string`, `number`, `integer`, `boolean`, `object`, `array`).
* **`properties`:** Defines the keys within an object.
* **`required`:** An array of keys that MUST be present.
* **`enum`:** A fixed list of allowed values (e.g., `["red", "green", "blue"]`).
* **`description`:** Human-readable text that tells the LLM what the field is for.

### Example Schema for a "Search" Tool
```json
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "description": "The search terms used to find information."
    },
    "max_results": {
      "type": "integer",
      "minimum": 1,
      "maximum": 10
    }
  },
  "required": ["query"]
}
```

### 🃏 Flashcard
> **Front:** Why is the "description" field in a JSON Schema so important for LLMs?
> <details><summary>Flip</summary>The LLM uses the description to understand <i>how</i> to fill the field. Without a clear description, the model might put the wrong data in the right key.</details>

---

## Phase 3: Advanced / Enterprise Patterns & Pitfalls

### At Scale
* **Strict Mode (OpenAI):** By setting `strict: true`, OpenAI guarantees the model's output will match the JSON Schema 100% of the time using grammar-constrained decoding.
* **Recursive Schemas:** Defining schemas that reference themselves (e.g., a "Comment" that can have "Sub-comments").

### Edge Cases & Bottlenecks
* **Deeply Nested Schemas:** Complex, multi-level schemas can confuse smaller LLMs. Keep schemas as flat as possible.
* **Schema Evolution:** Changing a schema (adding a required field) might break old agents that haven't been updated.

### Anti-Patterns
* ❌ **Vague Types:** Using `type: "string"` for a date instead of using `format: "date-time"`.
* ❌ **No Constraints:** Allowing an `age` field to be `-500` because you didn't set a `minimum`.
* ✅ **Zero-Shot Validation:** Always validate the AI's output against the schema before passing it to a sensitive function.

---

## Phase 4: Practical Implementation

### Validating JSON in Python (jsonschema library)

```python
from jsonschema import validate, ValidationError

# The Schema (The Rulebook)
schema = {
    "type": "object",
    "properties": {
        "price": {"type": "number"},
        "item": {"type": "string"}
    },
    "required": ["item"]
}

# The AI's Output (The Data)
ai_output = {"price": "10.00", "item": "Coffee"} # Error: price is a string!

try:
    validate(instance=ai_output, schema=schema)
    print("Success: Data is valid!")
except ValidationError as e:
    print(f"Validation Error: {e.message}")
    # Logic to tell the AI: "Price must be a number, not a string."
```

---

## Phase 5: Interview Preparation

### Q1: "How does JSON Schema help prevent Prompt Injection?"
<details><summary><b>Answer</b></summary>
While it doesn't stop the text itself from being malicious, it prevents <b>Structural Injection</b>. For example, if a model is tricked into trying to call an 'admin' tool, but your schema only allows it to call a 'user_profile' tool with specific, typed arguments, the validation step will block any attempt to send non-compliant fields or trigger unauthorized functions.
</details>

### Q2: "What is the difference between 'integer' and 'number' in JSON Schema?"
<details><summary><b>Answer</b></summary>
<b>'integer'</b> only allows whole numbers (..., -1, 0, 1, ...). <b>'number'</b> allows both integers and floating-point/decimal numbers (e.g., 3.14). Using 'integer' is a great way to ensure the LLM doesn't send fractional values for things like "count" or "id".
</details>

---

## Phase 6: Summary Cheatsheet & Action Plan

### 📋 TL;DR
* **JSON:** The data.
* **JSON Schema:** The rules for the data.
* **Required:** Fields that cannot be skipped.
* **Description:** The "Instructions" for the LLM.
* **Validation:** Checking the data against the rules.

### 📖 Industry Reads
1. **Spec:** [JSON Schema Draft 2020-12](https://json-schema.org/specification) — The latest standard.
2. **Docs:** [OpenAI Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs) — How models use schemas.

### 🚀 Actionable Steps
1. **Write your first Schema:** Create a schema for a "Recipe" object (title, ingredients list, cooking time).
2. **Test Validation:** Go to [jsonschemavalidator.net](https://www.jsonschemavalidator.net/) and try to break a schema with wrong data types.
3. **Pydantic to Schema:** If you use Python, learn how `pydantic` can automatically generate JSON Schemas for you.

### 🧭 Next Topic
> How do we chain these schemas into complex workflows? → [07_Software_Design_Patterns_AI.md](07_Software_Design_Patterns_AI.md)
