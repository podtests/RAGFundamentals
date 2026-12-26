"""
Run this FIRST:   python setup_check.py
It checks that Ollama is running and that both models are downloaded.
"""
import ollama

NEEDED = ["llama3.2", "nomic-embed-text"]

try:
    installed = [m.model for m in ollama.list().models]
except Exception as error:
    print("Could not talk to Ollama. Is it running?  (start it with: ollama serve)")
    print("Details:", error)
    raise SystemExit(1)

for name in NEEDED:
    found = any(m.startswith(name) for m in installed)
    print(("OK       " if found else "MISSING  ") + name,
          "" if found else f"  ->  run: ollama pull {name}")
