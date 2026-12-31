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
