# Emebbing_Checker_AI

Compare text representations locally. See the [local implementation guide](local-app/README.md).

## How it works

Compare text representations locally. The local implementation supports tF-IDF cosine similarity matrix and optional Ollama embeddings.

### Functional flow

```mermaid
flowchart TD
  I["Text strings"] --> P["Token counts and TF-IDF weighting"]
  P --> O["Similarity matrix"]
```

### Technical architecture

```mermaid
flowchart TD
  U["Text input"] --> T["Token counts"]
  T --> W["TF-IDF vectors"]
  W --> C["Cosine similarity"]
  U -. "Optional CLI" .-> O["Local Ollama embedding model"]
  O --> C
  C --> M["Similarity matrix"]
```

| Component | Responsibility |
| --- | --- |
| Local CLI or browser | Accept input and show results |
| Python comparison engine | Process the input |
| Optional local Ollama | Supply data or provide local storage |
| Ollama listens on 127.0.0.1:11434 | Runtime boundary or constraint |

## Quick start

From local-app, run

```sh
python3 ui.py
# CLI
python3 app.py "red car" "blue car"
```

Open http://127.0.0.1:7860 in your browser.

## Verification

Run `python3 test_app.py` from `local-app`.

## Limitations

TF-IDF measures lexical overlap. Semantic comparisons require an installed Ollama model. Compare checkpoints using vectors from the same model and version.

## Original project notes

# Emebbing_Checker_AI

A keyless local implementation is available in [local-app](local-app/README.md).

Run `cd local-app && python3 ui.py`, then open http://127.0.0.1:7860.

See the local guide for tests and limitations.
