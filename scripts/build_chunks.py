"""Split the Markdown docs into heading-based chunks for embedding / RAG.

Usage: uv run python scripts/build_chunks.py [docs_dir] [output.jsonl]
Each chunk keeps the page's front matter as metadata plus a heading path,
so a retriever can filter (for example doc_type=runbook) and cite the source.
"""

import json
import re
import sys
from pathlib import Path

import yaml

HEADING = re.compile(r"^(#{1,3})\s+(.*)")


def split_front_matter(text: str) -> tuple[dict, str]:
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        return yaml.safe_load(fm) or {}, body
    return {}, text


def chunk_page(path: Path, docs_dir: Path):
    meta, body = split_front_matter(path.read_text(encoding="utf-8"))
    url = path.relative_to(docs_dir).with_suffix("").as_posix() + "/"
    trail: list[str] = []
    buf: list[str] = []
    in_code = False

    def flush():
        text = "\n".join(buf).strip()
        if text:
            yield {
                "id": f"{url}#{len(trail)}-{'/'.join(trail)}",
                "url": url,
                "headings": list(trail),
                "text": text,
                **{k: meta[k] for k in ("title", "doc_type", "audience", "product", "tags") if k in meta},
            }

    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            in_code = not in_code
        m = None if in_code else HEADING.match(line)
        if m:
            yield from flush()
            buf = []
            level = len(m.group(1))
            trail = trail[: level - 1] + [m.group(2).strip()]
        buf.append(line)
    yield from flush()


def main() -> None:
    docs_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "docs")
    out = Path(sys.argv[2] if len(sys.argv) > 2 else "site/chunks.jsonl")
    out.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with out.open("w", encoding="utf-8") as f:
        for page in sorted(docs_dir.rglob("*.md")):
            for chunk in chunk_page(page, docs_dir):
                f.write(json.dumps(chunk, ensure_ascii=False) + "\n")
                count += 1
    print(f"Wrote {count} chunks to {out}")


if __name__ == "__main__":
    main()
