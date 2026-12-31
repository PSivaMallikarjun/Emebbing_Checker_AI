import argparse
import math
import re
from collections import Counter

def tokens(text):
    return re.findall(r"\b\w+\b", text.lower())

def compare(texts):
    counts = [Counter(tokens(t)) for t in texts]
    vocab = set().union(*(set(c) for c in counts))
    idf = {w: math.log((1 + len(counts)) / (1 + sum(w in c for c in counts))) + 1 for w in vocab}
    vectors = [{w: n * idf[w] for w,n in c.items()} for c in counts]
    def cosine(a,b):
        norm = math.sqrt(sum(v*v for v in a.values()) * sum(v*v for v in b.values()))
        return sum(v*b.get(w,0) for w,v in a.items()) / norm if norm else 0.0
    return [[round(cosine(a,b), 4) for b in vectors] for a in vectors]

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("texts", nargs="+")
    print(compare(p.parse_args().texts))
