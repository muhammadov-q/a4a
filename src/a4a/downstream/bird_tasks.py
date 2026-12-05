"""BIRD's dev questions in the format of run-model, with answers from running the gold query in the sandbox.

    uv run a4a bird-tasks [--max-rows 20]

The same as `a4a spider-tasks`, for BIRD's dev set (`a4a public-fetch --only bird` first): the gold query is run
twice on a copy of its database in the sandbox, and a question is kept when both runs give the same plain rows,
at most --max-rows of them. BIRD gives each question a hint (its "evidence", for example a formula or what a
value means); the hint is part of the question, as in BIRD's usual setting.

BIRD's databases are larger than Spider's (up to 598 MB), and some gold queries are slow. A gold query that
does not finish within the worker's 5 seconds is stopped and its question is not kept: the SQL tool stops a
model's query after 10 seconds, so every kept question can be answered by a query at least twice as slow as the
gold one. The queries run BATCH at a time, so a slow query costs only its own batch time.

Writes out/downstream/bird/tasks/<database>.jsonl and out/downstream/bird/tasks.md. BIRD is under
CC BY-SA 4.0, and so are these files.
"""

import argparse
import json
import os
from collections import Counter
from pathlib import Path

from a4a.databases.fetch import sha256_of
from a4a.downstream.fetch import CACHE, bird_dev
from a4a.downstream.spider_tasks import ordered, rows_expression
from a4a.paths import REPO_ROOT
from a4a.sources.base import run_drafts
from a4a.sources.python_repository import drop_box
from a4a.sources.sqlite_database import STEPS, SqliteDatabase

OUT = REPO_ROOT / "out" / "downstream" / "bird"
MAX_ROWS = 20
BATCH = 20
# The worker stops an item after 5 seconds by an alarm; Python runs the alarm's handler only between its own
# steps, so without a progress handler a slow query inside SQLite would not be stopped until it ends.
TIMED = [*STEPS, "db.set_progress_handler(lambda: 0, 10_000)"]
TASK = "In the SQLite database `{database}`: {question}{hint}\n\nGive the result as a JSON value: one value, a list of values, or a list of rows (each row a list)."


def why_not(result: dict) -> str:
    error = str(result.get("error") or "")
    if result["status"] == "timeout" or "interrupted" in error:
        return "the gold query takes longer than 5 seconds"
    if "too long" in error:
        return "the result is too long for the worker"
    if result["status"] == "not_json":
        return "not plain JSON"
    return "text that is not UTF-8" if "decode to UTF-8" in error else "the gold query fails"


def answers(database: str, file: Path, queries: list[str]) -> list[tuple[list | None, str]]:
    """Per query (its rows, "ok"), or (None, why not), from two runs in a sandbox with a copy of the database."""
    source = SqliteDatabase({"name": f"bird-{database}-{os.getpid()}"}, file)
    drafts = [{"module": None, "steps": TIMED, "expression": rows_expression(q)} for q in queries]
    found = []
    try:
        box = source.box(source.box_name)
        for start in range(0, len(drafts), BATCH):
            batch = drafts[start:start + BATCH]
            first, second = run_drafts(box, batch), run_drafts(box, batch)
            if first is None or second is None:
                raise RuntimeError(f"{database}: the sandboxed run did not finish")
            for a, b in zip(first, second):
                if a["status"] != "ok":
                    found.append((None, why_not(a)))
                elif b["status"] != "ok":
                    found.append((None, why_not(b)))
                else:
                    found.append((a["value"], "ok") if a["value"] == b["value"] else (None, "two runs differ"))
    finally:
        drop_box(source.box_name)
    return found


def task(question: dict, rows: list, zip_sha256: str) -> dict:
    database, evidence = question["db_id"], question.get("evidence", "").strip()
    return {"id": f"{database}-{question['question_id']:04d}", "kind": database, "horizon": "short",
            "task": TASK.format(database=database, question=question["question"].strip(), hint=f"\nHint: {evidence}" if evidence else ""),
            "answer": rows, "check": {"kind": "rows", "ordered": ordered(question["SQL"])}, "reference_calls": [], "reference_call_count": 1,
            "library_functions": [], "source_repo": f"bird-dev@{zip_sha256[:7]}", "reference_code": [question["SQL"]],
            "provenance": {"benchmark": "bird", "split": "dev", "question_id": question["question_id"], "difficulty": question.get("difficulty"),
                           "answer_from": "the gold query, run twice in the sandbox with the same result"}}


def build(dev: Path, out: Path, max_rows: int, zip_sha256: str) -> dict:
    """Every kept question, by database, written to out/tasks/. Returns what was kept and why the rest was not."""
    questions = json.loads((dev / "dev.json").read_text(encoding="utf-8"))
    by_database: dict[str, list[dict]] = {}
    for question in questions:
        by_database.setdefault(question["db_id"], []).append(question)
    (out / "tasks").mkdir(parents=True, exist_ok=True)
    summary = {"questions": len(questions), "databases": {}, "dropped": Counter(), "rows": Counter(), "difficulty": Counter()}
    for database, mine in sorted(by_database.items()):
        rows = answers(database, dev / "database" / f"{database}.sqlite", [q["SQL"] for q in mine])
        kept = []
        for question, (result, why) in zip(mine, rows):
            if result is None:
                summary["dropped"][why] += 1
            elif len(result) > max_rows:
                summary["dropped"][f"more than {max_rows} rows"] += 1
            else:
                kept.append(task(question, result, zip_sha256))
                summary["rows"]["0" if not result else "1" if len(result) == 1 else "2 to 5" if len(result) <= 5 else f"6 to {max_rows}"] += 1
                summary["difficulty"][question.get("difficulty") or "not given"] += 1
        (out / "tasks" / f"{database}.jsonl").write_text("".join(json.dumps(t) + "\n" for t in kept), encoding="utf-8")
        summary["databases"][database] = {"questions": len(mine), "kept": len(kept), "ordered": sum(t["check"]["ordered"] for t in kept)}
        print(f"{database}: {len(kept)} of {len(mine)}", flush=True)
    return summary


def report(summary: dict, max_rows: int) -> str:
    kept = sum(d["kept"] for d in summary["databases"].values())
    lines = ["# BIRD's dev questions, with answers from the gold query", "",
             f"{kept} of {summary['questions']} questions kept, on {len(summary['databases'])} databases. A question is kept when its gold query, run twice in the sandbox, "
             f"finishes within 5 seconds and gives the same plain rows, at most {max_rows} of them. The question includes BIRD's hint. A model answers with a value; "
             "it is right when the value gives the same rows as the gold query (in order if the query orders them at the top level, columns in any order). "
             "This is close to BIRD's execution accuracy, not its official metric.", "",
             "| Not kept | Questions |", "| --- | --- |", *(f"| {reason} | {n} |" for reason, n in summary["dropped"].most_common()), "",
             "| Rows in the answer | Questions |", "| --- | --- |", *(f"| {k} | {summary['rows'][k]} |" for k in ("0", "1", "2 to 5", f"6 to {max_rows}") if summary["rows"][k]), "",
             "| BIRD's difficulty | Kept |", "| --- | --- |", *(f"| {k} | {n} |" for k, n in summary["difficulty"].most_common()), "",
             "| Database | Questions | Kept | Ordered |", "| --- | --- | --- | --- |",
             *(f"| `{name}` | {d['questions']} | {d['kept']} | {d['ordered']} |" for name, d in summary["databases"].items()), "",
             "BIRD is under CC BY-SA 4.0 (https://bird-bench.github.io/), and so are the files in this folder.", ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--max-rows", type=int, default=MAX_ROWS, help="keep a question only if its answer has at most this many rows")
    args = parser.parse_args()
    if not (bird_dev() / "dev.json").is_file():
        parser.error("run `a4a public-fetch --only bird` first")
    summary = build(bird_dev(), OUT, args.max_rows, sha256_of(CACHE / "bird" / "dev.zip"))
    (OUT / "tasks.md").write_text(report(summary, args.max_rows), encoding="utf-8")
    print(f"-> {(OUT / 'tasks.md').relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
