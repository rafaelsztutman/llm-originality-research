from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

ANSWER_FORMAT = (
    "Reply with one idea only, in 40 to 70 words, as plain prose. "
    "No preamble, no title, no list."
)


@dataclass(frozen=True)
class Task:
    id: str
    type: str
    prompt: str
    held_out: bool = False
    answer_format: str = ANSWER_FORMAT  # puzzles ask for code, an expression or a word instead

    @property
    def brief(self) -> str:
        """The task as given to the model for a final answer."""
        return f"{self.prompt}\n\n{self.answer_format}"


def load_tasks(select: str = "tuning") -> list[Task]:
    """select: 'tuning' (not held out), 'held_out', 'meta', 'puzzles', 'all', or comma-separated ids."""
    doc = yaml.safe_load((ROOT / "tasks.yaml").read_text())
    tasks = [Task(**t) for t in doc["tasks"]]
    pz = yaml.safe_load((ROOT / "puzzles.yaml").read_text())
    puzzles = [
        Task(id=t["id"], type=f"puzzle_{t['kind']}", prompt=t["prompt"], answer_format=pz["formats"][t["kind"]])
        for t in pz["puzzles"]
    ]
    if select == "puzzles":
        return puzzles
    meta = [
        Task(id=t["id"], type=t["type"], prompt=f"{doc['meta_preamble']}\n\n{t['prompt']}")
        for t in doc.get("meta_tasks", [])
    ]
    if select == "all":
        return tasks + meta
    if select == "meta":
        return meta
    if select == "tuning":
        return [t for t in tasks if not t.held_out]
    if select == "held_out":
        return [t for t in tasks if t.held_out]
    ids = select.split(",")
    by_id = {t.id: t for t in tasks + meta + puzzles}
    return [by_id[i] for i in ids]
