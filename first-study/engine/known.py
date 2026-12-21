"""A pool of known ideas per task, used as the reference for "known distance".

Default distance only says an answer is not what one model says by default.
Known distance asks whether anything like the answer is in a wider list of
ideas that already exist or are commonly proposed. The answer is first reduced
to a one-line gist, then compared with the nearest pool entry. The pool comes from:

  - models asked directly to enumerate known answers (several models, several seeds)
  - the "expected answers" lists that exhaust_obvious produces as its first step

    uv run python -m engine.known --models ollama:qwen3.6:35b-a3b,ollama:gpt-oss:20b
    uv run python -m engine.known --harvest data/runs/round1.jsonl

The pool is stored in data/known/<task>.jsonl, one idea per line with its source.
It is only as wide as the models that wrote it: a stronger enumerator (a
frontier model, or a web search) would make it a better stand-in for "known".
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from .models import get_client, stable_seed
from .run import load_rows
from .tasks import load_tasks

ROOT = Path(__file__).resolve().parent.parent
KNOWN_DIR = ROOT / "data" / "known"

ENUMERATE = (
    "{prompt}\n\nList 40 answers to this that already exist, are widely used, or are "
    "commonly proposed. Cover as many different kinds as you can, from the most obvious "
    "to the less common but still known. One line each, 8 to 20 words, numbered. "
    "No commentary."
)

GIST = (
    "State the core idea of the following answer as one line of 8 to 20 words, in the "
    "style of a list entry. Leave out benefits and justification. Reply with the line "
    "only.\n\nAnswer: {answer}"
)
GIST_MODEL = "ollama:qwen3.6:35b-a3b"


def gist(client, answer: str) -> str:
    """The answer reduced to one line, so it can be compared with pool entries of
    the same form. Comparing full paragraphs with one-line entries does not work:
    plain answers then score as far from the pool as unusual ones."""
    return client.generate(GIST.format(answer=answer), seed=0, temperature=0.0, max_tokens=60).strip().strip('"')


_LINE = re.compile(r"^\s*\d+\s*[.)\]:-]\s*(.+?)\s*$")


def parse_list(text: str) -> list[str]:
    """Numbered lines, with markdown emphasis removed and very short lines dropped."""
    items = []
    for line in text.splitlines():
        m = _LINE.match(line)
        if m:
            item = re.sub(r"[*_`]+", "", m.group(1)).strip()
            if len(item.split()) >= 3:
                items.append(item)
    return items


def known_pool(task_id: str) -> list[str]:
    path = KNOWN_DIR / f"{task_id}.jsonl"
    if not path.exists():
        return []
    return list(dict.fromkeys(r["text"] for r in load_rows(path)))


def _add(task_id: str, items: list[str], source: str) -> int:
    KNOWN_DIR.mkdir(parents=True, exist_ok=True)
    path = KNOWN_DIR / f"{task_id}.jsonl"
    have = {r["text"] for r in load_rows(path)}
    new = [i for i in dict.fromkeys(items) if i not in have]
    with path.open("a") as f:
        for i in new:
            f.write(json.dumps({"text": i, "source": source}) + "\n")
    return len(new)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default="", help="comma-separated client specs to enumerate with")
    ap.add_argument("--seeds", type=int, default=2, help="enumerations per model per task")
    ap.add_argument("--tasks", default="all")
    ap.add_argument("--harvest", default="", help="run file whose exhaust_obvious lists are added")
    args = ap.parse_args(argv)

    for spec in filter(None, args.models.split(",")):
        client = get_client(spec)
        for task in load_tasks(args.tasks):
            added = 0
            for s in range(args.seeds):
                reply = client.generate(
                    ENUMERATE.format(prompt=task.prompt), seed=stable_seed("known", task.id, s),
                    temperature=0.8, max_tokens=1600,
                )
                added += _add(task.id, parse_list(reply), f"enumerated:{spec}")
            print(f"{spec} {task.id}: +{added} (pool {len(known_pool(task.id))})", flush=True)

    if args.harvest:
        added = 0
        for r in load_rows(Path(args.harvest)):
            if r["mechanism"] == "exhaust_obvious" and r.get("trace"):
                added += _add(r["task"], parse_list(r["trace"][0]["reply"]), f"expected:{r['model']}")
        print(f"harvested +{added} from {args.harvest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
