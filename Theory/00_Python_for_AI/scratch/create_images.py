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
    "imports_flow.png": """
graph TD
    A[Python Script] -->|import| B(Standard Library)
    A -->|import| C(Third-party Library)
    A -->|import| D(Local Module)
    B --> E[json, os, sys]
    C --> F[requests, pydantic, openai]
    D --> G[my_custom_class.py]
    style A fill:#4CAF50,stroke:#333,stroke-width:2px;
""",
    "classes_flow.png": """
classDiagram
    class LLMConfig {
        +String model_name
        +float temperature
        +generate_response(prompt) String
    }
    class OpenAIConfig {
        +String api_key
        +generate_response(prompt) String
    }
    LLMConfig <|-- OpenAIConfig
""",
    "functions_flow.png": """
graph LR
    A[User Prompt] --> B(LLM Agent)
    B -->|Function Call| C{Tool Executor}
    C --> D[Weather API]
    C --> E[Database]
    D --> C
    E --> C
    C -->|JSON Result| B
    B --> F[Final Answer]
""",
    "json_flow.png": """
graph TD
    A[Raw Text/String] -->|json.loads| B(Python Dictionary)
    B -->|Extract Data| C[Data Processing]
    C --> D(Updated Dictionary)
    D -->|json.dumps| E[String/JSON Payload]
    E --> F[API Request]
"""
}

base_dir = r"c:\Users\MANEESH\AntiGravity\Learn_AI\Theory\00_Python_for_AI\images"

for filename, code in diagrams.items():
    output_path = os.path.join(base_dir, filename)
    generate_mermaid_image(code.strip(), output_path)
