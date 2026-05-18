import base64
import requests
import json
import os

def generate_mermaid_image(code, output_path):
    state = {
        "code": code,
        "mermaid": {"theme": "dark"}
    }
    encoded = base64.b64encode(json.dumps(state).encode('utf-8')).decode('utf-8')
    url = f"https://mermaid.ink/img/{encoded}"
    
    response = requests.get(url)
    if response.status_code == 200:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, 'wb') as f:
            f.write(response.content)
        print(f"Saved {output_path}")
    else:
        print(f"Failed to generate {output_path}: {response.status_code} - {response.text}")

diagrams = {
    "pydantic_flow.png": """
graph TD
    A[Unstructured LLM Output] --> B(JSON Parsing)
    B --> C{Pydantic BaseModel}
    C -->|Schema Match| D[Strictly Typed Python Object]
    C -->|Missing/Wrong Type| E[ValidationError]
    E -->|Feedback Loop| F[Ask LLM to fix format]
""",
    "async_flow.png": """
sequenceDiagram
    participant Main as Main Thread (Event Loop)
    participant API1 as LLM Call 1
    participant API2 as LLM Call 2
    
    Main->>API1: await generate(prompt_1)
    Main->>API2: await generate(prompt_2)
    Note over Main,API2: Main thread is FREE to do other work while waiting!
    API1-->>Main: Response 1
    API2-->>Main: Response 2
""",
    "error_flow.png": """
graph TD
    A[Start API Call] --> B{Try Block}
    B -->|Success| C[Return Response]
    B -->|RateLimitError 429| D[Except Block]
    D --> E(Wait with Exponential Backoff)
    E --> A
    B -->|ConnectionError| F[Log Error & Alert]
"""
}

base_dir = r"c:\Users\MANEESH\AntiGravity\Learn_AI\Theory\00_Python_for_AI\images"

for filename, code in diagrams.items():
    output_path = os.path.join(base_dir, filename)
    generate_mermaid_image(code.strip(), output_path)
