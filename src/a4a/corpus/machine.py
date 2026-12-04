"""Library questions whose answer depends on the machine they were verified on.

    uv run a4a corpus-machine [--tasks tasks] [--zone America/Los_Angeles] [--only package ...]

A question is kept when two runs of its code agree, but both runs were on one machine, so an answer that
comes from that machine looks verified too. For every question in out/corpus/<tasks>/ this command

  1. runs its verified example again, twice, in the library's own environment and sandbox, with the time
     zone set to `--zone`. The sandbox already fixes the locale (C.UTF-8) and the Python version. The
     answer is "moved" when the new runs agree with each other but not with the kept answer, under the
     question's own check, and "failed" when they give no answer or differ;
  2. searches the code of every question for names that read the machine (the local time zone, the clock,
     the platform, the environment). This finds what a change of time zone cannot, such as the platform
     tags of `packaging.tags` or a time zone file read by its path. A name is only a hint: the report shows
     the code, and a person decides.

Changes no question. Writes out/corpus/machine-<tasks>.json and .md.
"""

import argparse
import json
import re
import time
from collections import Counter
from dataclasses import dataclass

from a4a.corpus.exercises import judge
from a4a.corpus.scan import OUT, folder_name
from a4a.corpus.variant import examples_by_id
from a4a.evaluation.exercise_check import check
from a4a.repo2tools.pipeline import Box
from a4a.sources.base import run_drafts
from a4a.sources.python_repository import box_for, drop_box

# what a name in the code may read from the machine
READS = {
    "local time zone": r"\btzlocal\b|/etc/localtime|\bgettz\(\s*\)|\bastimezone\(\s*\)|\bmktime\b|\blocaltime\b|\bfromtimestamp\b",
    "clock": r"\.now\(|\btoday\(|\butcnow\b|\btime\.time\b|\bmonotonic\b",
    "platform": r"\bplatform_tags\b|\bsys_tags\b|\bmac_platforms\(\s*\)|\bplatform\.\w+\(|\bsys\.platform\b|\bos\.name\b|\bsysconfig\b",
    "environment": r"\bos\.environ\b|\bgetenv\b|\bgetcwd\b|\bexpanduser\b|\bPath\.home\b|\bgethostname\b|\bcpu_count\b|\bgetuser\b",
}


@dataclass
class ZonedBox(Box):
    """A sandbox whose runs see another time zone."""

    zone: str = "UTC"

    @property
    def clean_env(self) -> dict:
        return super().clean_env | {"TZ": self.zone}


def reads_of(code: str) -> list[str]:
    """What the code may read from the machine, by the names it uses."""
    return [what for what, pattern in READS.items() if re.search(pattern, code)]


def outcome(question: dict, first: dict, second: dict) -> str:
    """same, moved (both new runs give another answer) or failed (an error, or the new runs differ)."""
    if judge({"documented": None}, first, second) != "verified":
        return "failed"
    return "same" if check(question, first["value"]) else "moved"


def rerun(questions: list[dict], examples: dict[str, dict], candidate: dict, zone: str) -> list[dict]:
    """One row per question of one library: what the code may read, and what two new runs in `zone` give."""
    rows, found = [], []
    for question in questions:
        row = {"id": question["id"], "package": question["kind"], "reads": reads_of("\n".join(question["reference_code"])),
               "answer": question["answer"], "code": question["reference_code"]}
        example = examples.get(question["id"])
        if example is None:
            row["outcome"] = "no_example"
        else:
            found.append((question, row, {"module": example.get("module"), "steps": example["steps"], "expression": example["expression"]}))
        rows.append(row)
    set_name = f"machine-{folder_name(candidate['repo'])}"
    try:
        if found:
            box = box_for(candidate, set_name)
            zoned = ZonedBox(box.env_dir, box.scratch, box.profile, zone)
            drafts = [draft for _, _, draft in found]
            first, second = run_drafts(zoned, drafts), run_drafts(zoned, drafts)
            if first is None or second is None:
                raise RuntimeError("the sandboxed run did not finish")
            for (question, row, _), a, b in zip(found, first, second):
                row["outcome"] = outcome(question, a, b)
                if row["outcome"] != "same":
                    row["new_answer"] = a["value"] if a["status"] == "ok" else a["status"]
    finally:
        drop_box(set_name)
    return rows


def report(rows: list[dict], tasks: str, zone: str, machine_zone: str) -> str:
    packages = list(dict.fromkeys(r["package"] for r in rows))
    lines = [f"# Library questions that depend on the machine ({tasks})", "",
             f"The code of every question ran again, twice, in its library's sandbox with the time zone `{zone}`; the questions were verified "
             f"on a machine in `{machine_zone}`. The sandbox fixes the locale and the Python version. A name in the code that may read the "
             "machine is only a hint: read the code below.", "",
             "| Package | Questions | Same answer | Another answer | No answer | Code names a machine read |", "| --- | --- | --- | --- | --- | --- |"]
    for package in packages:
        mine = [r for r in rows if r["package"] == package]
        counts = Counter(r["outcome"] for r in mine)
        lines.append(f"| `{package}` | {len(mine)} | {counts['same']} | {counts['moved']} | {counts['failed']} | {sum(1 for r in mine if r['reads'])} |")
    counts = Counter(r["outcome"] for r in rows)
    lines += ["", f"Together: {len(rows)} questions; {counts['moved']} give another answer, {counts['failed']} no answer, "
              f"{counts['no_example']} have no verified example to run; the code of {sum(1 for r in rows if r['reads'])} names a machine read.", ""]
    listed = [r for r in rows if r["outcome"] != "same" or r["reads"]]
    if listed:
        lines += ["| Question | New runs | Code names | Kept answer | New answer | Code |", "| --- | --- | --- | --- | --- | --- |"]
        lines += [f"| `{r['id']}` | {r['outcome']} | {', '.join(r['reads']) or '-'} | `{json.dumps(r['answer'])[:60]}` | "
                  f"`{json.dumps(r.get('new_answer', r['answer']))[:60]}` | `{' ; '.join(r['code'])[:200].replace('|', '/')}` |" for r in listed]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tasks", default="tasks", help="the question set: a folder under out/corpus/")
    parser.add_argument("--zone", default="America/Los_Angeles", help="the time zone of the new runs; one far from the machine's own")
    parser.add_argument("--only", nargs="+", help="only these packages")
    args = parser.parse_args()
    scanned = {folder_name(r["repo"]): r for r in json.loads((OUT / "static.json").read_text())["repositories"] if not r["error"]}
    examples = examples_by_id(OUT / "exercises", OUT / "targets")
    rows = []
    for path in sorted((OUT / args.tasks).glob("*.jsonl")):
        questions = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        if not questions or (args.only and questions[0]["kind"] not in args.only):
            continue
        mine = rerun(questions, examples, scanned[path.stem], args.zone)
        rows += mine
        print(f"{questions[0]['kind']}: {dict(Counter(r['outcome'] for r in mine))}", flush=True)
    if not args.only:
        machine_zone = "/".join(dict.fromkeys(time.tzname))
        result = {"tasks": args.tasks, "zone": args.zone, "machine_zone": machine_zone, "questions": rows}
        (OUT / f"machine-{args.tasks}.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
        (OUT / f"machine-{args.tasks}.md").write_text(report(rows, args.tasks, args.zone, machine_zone), encoding="utf-8")
        print(f"-> out/corpus/machine-{args.tasks}.md")


if __name__ == "__main__":
    main()
