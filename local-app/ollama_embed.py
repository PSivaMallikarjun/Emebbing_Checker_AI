"""Optional local Ollama embeddings. Start Ollama and install a model first."""
import argparse
import http.client
import json
import math
import re

def embeddings(model, texts):
    if not re.fullmatch(r"[A-Za-z0-9_.:/-]{1,120}", model):
        raise ValueError("Invalid model name")
    conn = http.client.HTTPConnection("127.0.0.1", 11434, timeout=60)
    try:
        conn.request("POST", "/api/embed", json.dumps({"model": model, "input": texts}),
                     {"Content-Type":"application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise RuntimeError("Local embedding request failed")
        return json.loads(response.read(16000000))["embeddings"]
    finally:
        conn.close()

def similarity(a,b):
    if len(a) != len(b):
        raise ValueError("Vector dimensions differ")
    norm = math.sqrt(sum(x*x for x in a) * sum(x*x for x in b))
    return sum(x*y for x,y in zip(a,b)) / norm if norm else 0.0

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--model", required=True)
    p.add_argument("texts", nargs="+")
    a=p.parse_args()
    vectors=embeddings(a.model,a.texts)
    print(json.dumps([[round(similarity(x,y),4) for y in vectors] for x in vectors]))
