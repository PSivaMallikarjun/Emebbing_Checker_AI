# Compare text embeddings locally using TF-IDF

Python 3.12, standard library only. No API keys or network access required.

Run tests from this directory with `python3 test_app.py`. Run `python3 app.py --help` for arguments.

This is a local implementation. Review inputs and results before operational use.

For a local browser interface, run `python3 ui.py` and open http://127.0.0.1:7860. The interface binds to localhost.

## Local model embeddings

The default interface compares TF-IDF vectors. For semantic embeddings, run an installed Ollama embedding model locally and use

```sh
python3 ollama_embed.py --model YOUR_INSTALLED_MODEL "red car" "scarlet vehicle"
```

The adapter connects only to 127.0.0.1:11434. Compare vectors from the same model and version. For training epochs, export each checkpoint's vectors and compare them using the similarity function. No training is performed here.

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
