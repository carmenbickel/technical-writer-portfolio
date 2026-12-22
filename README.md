# Application site — Senior Technical Writer (Software / AI)

Docs-as-code portfolio built with Material for MkDocs.

```bash
uv sync                    # install
uv run mkdocs serve        # preview at http://127.0.0.1:8000
uvx vale docs              # terminology check
uv run mkdocs build --strict
uv run python scripts/build_chunks.py
```

Live site: https://carmenbickel.github.io/technical-writer-portfolio/

Pull requests run the checks. Merging to `main` publishes the site.
