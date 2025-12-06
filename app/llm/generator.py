import requests
import json

class LLM:
    def __init__(self, model_name="llama3"):
        print(f"\n[LLM] Using Ollama model: {model_name}")
        self.url = "http://localhost:11434/api/generate"
        self.model = model_name

    def answer(self, query, context):
        print("\n[LLM] Generating answer with Llama 3...")
        print(f"[LLM] Query: {query}")
        print(f"[LLM] Context length: {len(context)} characters")

        payload = {
            "model": self.model,
            "prompt": f"Context:\n{context}\n\nQuestion: {query}",
            "stream": False
        }

        response = requests.post(self.url, json=payload)
        data = response.json()

        print("[LLM] Response received")
        print(f"[LLM] Answer preview: {data['response'][:120]}...")

        return data["response"]
