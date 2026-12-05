"""Tests for the public benchmarks: small stand-ins made here, run in the real sandbox. Needs uv; no download, no model."""

import gzip
import json
import sqlite3
import zipfile

import pytest

from a4a.downstream import bird_tasks, fetch, humaneval, mbpp, report, spider, spider_tasks
from a4a.evaluation.exercise_check import check, rows_match
from a4a.repo2tools import pipeline
from a4a.training import data


def test_an_answer_gives_the_rows_of_the_query_in_any_reasonable_shape():
    assert rows_match(6, [[6]], False) and rows_match("6", [[6]], False) and rows_match(6.0, [[6]], False)
    assert rows_match(["a", "b"], [["b"], ["a"]], False) and not rows_match(["a", "b"], [["b"], ["a"]], True)
    assert rows_match([["a", "b"]], [["b"], ["a"]], False) and rows_match([["a", "b"]], [["a", "b"]], False)  # one column wrapped once more, or one row
    assert rows_match(["Bern", 3], [["Bern", 3]], False)  # one row as a flat list
    assert rows_match([[3, "Bern"], [1, "Basel"]], [["Bern", 3], ["Basel", 1]], True)  # columns in another order
    assert rows_match([{"city": "Bern", "n": 3}], [["Bern", 3]], False)  # rows as objects
    assert rows_match(31.50004, [[31.5]], False) and not rows_match(31.6, [[31.5]], False)
    assert rows_match([], [], False) and rows_match(None, [], False) and rows_match(None, [[None]], False)
    assert not rows_match([["a"], ["a"]], [["a"]], False)  # a row twice is not the same result
    assert not rows_match([[1, 2]], [[1, 2, 3]], False)
    assert check({"answer": [[2]], "check": {"kind": "rows"}}, 2)


def test_only_an_order_by_outside_every_bracket_orders_the_result():
    assert spider_tasks.ordered("SELECT name FROM singer ORDER BY age DESC")
    assert not spider_tasks.ordered("SELECT name FROM singer WHERE age = (SELECT age FROM singer ORDER BY age LIMIT 1)")
    assert not spider_tasks.ordered("SELECT name FROM singer WHERE note = 'order by me'")


def spider_zip(path, names=("shop",), dev_name="dev.json"):
    with zipfile.ZipFile(path, "w") as zipped:
        questions = [{"db_id": names[0], "question": "How many shops are there?", "query": "SELECT count(*) FROM shop"},
                     {"db_id": names[0], "question": "List the cities.", "query": "SELECT city FROM shop"},
                     {"db_id": names[0], "question": "List all ids.", "query": "SELECT id FROM shop ORDER BY id"}]
        zipped.writestr(f"spider_data/{dev_name}", json.dumps(questions))
        for name in names:
            database = path.parent / f"{name}.sqlite"
            db = sqlite3.connect(database)
            db.executescript("CREATE TABLE shop (id INTEGER PRIMARY KEY, city TEXT); INSERT INTO shop VALUES (1, 'Bern'), (2, 'Basel'), (3, 'Bern');")
            db.commit()
            db.close()
            zipped.write(database, f"spider_data/database/{name}/{name}.sqlite")
    return path


def test_only_the_dev_set_is_taken_out_of_the_zip_and_names_must_be_plain(tmp_path):
    found = fetch.extract_spider(spider_zip(tmp_path / "spider.zip"), tmp_path / "dev")
    assert found["questions"] == 3 and found["databases"] == 1
    assert sorted(p.name for p in (tmp_path / "dev" / "database").iterdir()) == ["shop.sqlite"]
    (tmp_path / "bad").mkdir()
    with pytest.raises(RuntimeError, match="not plain names"):
        fetch.extract_spider(spider_zip(tmp_path / "bad" / "spider.zip", names=("shop; DROP",)), tmp_path / "dev2")
    assert not (tmp_path / "dev2" / "dev.json").exists()


def test_spider_questions_get_their_answers_from_the_gold_query_in_the_sandbox(tmp_path, monkeypatch):
    monkeypatch.setattr(pipeline, "CACHE", tmp_path / "cache")
    fetch.extract_spider(spider_zip(tmp_path / "spider.zip"), tmp_path / "dev")
    summary = spider_tasks.build(tmp_path / "dev", tmp_path / "out", max_rows=2, zip_sha256="abc1234567")
    assert summary["dropped"] == {"more than 2 rows": 2} and summary["databases"]["shop"]["kept"] == 1
    kept = [json.loads(line) for line in (tmp_path / "out" / "tasks" / "shop.jsonl").read_text().splitlines()]
    assert kept[0]["id"] == "shop-0000" and kept[0]["answer"] == [[3]] and kept[0]["check"] == {"kind": "rows", "ordered": False}
    assert "`shop`" in kept[0]["task"] and kept[0]["source_repo"] == "spider-dev@abc1234"
    assert not list((tmp_path / "cache" / "envs").glob("examples-spider-shop-*"))  # the sandbox is deleted afterwards
    found = spider.databases(tmp_path / "out" / "tasks", tmp_path / "dev")
    assert found == [{"stem": "shop", "path": tmp_path / "out" / "tasks" / "shop.jsonl", "tasks": 1, "file": tmp_path / "dev" / "database" / "shop.sqlite"}]


def test_spider_runs_never_become_training_data():
    match = data.RUN.match("qwen3-32b-tools-spider1-concert_singer-sql-repair.jsonl.gz")
    parser_default = ["bench2", "aimed1", "db1"]
    assert match["set"] == spider.TAG and spider.TAG not in parser_default


PROBLEM = {"task_id": "HumanEval/0", "entry_point": "add", "prompt": "import math\n\n\ndef helper(x):\n    return x\n\n\ndef add(a, b):\n    \"\"\"Add two numbers.\"\"\"\n",
           "test": "def check(candidate):\n    assert candidate(1, 2) == 3\n    assert helper(4) == 4\n", "canonical_solution": "    return a + b\n"}


def test_a_humaneval_reply_is_read_as_a_function_or_as_a_body():
    whole = humaneval.code_of("Here it is:\n```python\ndef add(a, b):\n    return a + b\n\nif __name__ == '__main__':\n    print(add(input(), 1))\n```\nDone.")
    assert "input" not in whole and whole.startswith("def add(")
    program = humaneval.program(PROBLEM, whole)
    assert program.count("def add(") == 1 and "def helper(x)" in program and program.endswith("check(add)\n")
    assert humaneval.program(PROBLEM, "    return a + b\n").startswith(PROBLEM["prompt"])


def test_humaneval_programs_run_in_the_sandbox_with_a_time_limit(tmp_path, monkeypatch):
    monkeypatch.setattr(pipeline, "CACHE", tmp_path / "cache")
    programs = [humaneval.program(PROBLEM, "    return a + b\n"), humaneval.program(PROBLEM, "    return a - b\n"),
                humaneval.program(PROBLEM, "    while True:\n        pass\n"), humaneval.program(PROBLEM, "    return open('/etc/hosts', 'w')\n")]
    ran = humaneval.run_programs(programs, "humaneval-test", seconds=3)
    assert [r["status"] for r in ran] == ["passed", "failed", "timeout", "error"]
    assert not (tmp_path / "cache" / "envs" / "humaneval-test").exists()


def test_humaneval_problems_are_read_from_the_pinned_file(tmp_path):
    path = tmp_path / "HumanEval.jsonl.gz"
    with gzip.open(path, "wt") as file:
        file.write(json.dumps(PROBLEM) + "\n")
    assert humaneval.problems(path) == [PROBLEM]


def test_each_trained_student_is_compared_with_its_untrained_base():
    found = {"spider": {"qwen3-4b": {"a": True, "b": False, "c": False}, "qwen3-4b-rec4-f2": {"a": True, "b": True, "c": True}, "qwen3-8b": {"a": True, "b": True, "c": False}},
             "humaneval": {"qwen3-4b": {"h": True}}}
    table = {r["model"]: r for r in report.rows(found)}
    trained = table["qwen3-4b-rec4-f2"]
    assert (trained["base"], trained["recipe"], trained["fold"]) == ("qwen3-4b", "rec4", "f2")
    assert trained["spider"] == {"right": 3, "questions": 3, "against_base": {"only_base": 0, "only_model": 2, "p": 0.5}}
    assert "against_base" not in table["qwen3-8b"]["spider"] and "humaneval" not in trained
    text = report.report(list(table.values()))
    assert "| `qwen3-4b-rec4-f2` | 3 of 3 (100%) | 0 / 2, p = 0.5 | not run |  |" in text and "| `qwen3-4b` | rec4 | 1 |" in text


def test_each_spider_question_ends_in_one_kind():
    assert spider.kind_of({"passed": True, "finish": "answered", "answer": [[1]]}) == "right"
    assert spider.kind_of({"passed": False, "finish": "max_steps", "answer": None}) == "no_answer"
    assert spider.kind_of({"passed": False, "finish": "answered", "answer": {"error": "no such table: car"}}) == "error"
    assert spider.kind_of({"passed": False, "finish": "answered", "answer": [[2]]}) == "wrong"
    text = "\n".join(report.sql_kinds({"m": {"kinds": {"right": 1, "error": 2, "no_answer": 3, "wrong": 4}, "calls_per_question": 7.5}}))
    assert "| `m` | 1 | 2 | 3 | 4 | 7.5 |" in text


SLOW = "WITH RECURSIVE n(x) AS (SELECT 1 UNION ALL SELECT x + 1 FROM n WHERE x < 2000000000) SELECT count(*) FROM n"


def bird_zip(path, names=("club",)):
    """A stand-in for BIRD's dev zip: dev.json and a zip inside it with the databases."""
    questions = [{"question_id": 0, "db_id": names[0], "question": "How many members are there?", "evidence": "a member is a row of member", "SQL": "SELECT count(*) FROM member",
                  "difficulty": "simple"},
                 {"question_id": 1, "db_id": names[0], "question": "List the names.", "evidence": "", "SQL": "SELECT name FROM member ORDER BY name", "difficulty": "moderate"},
                 {"question_id": 2, "db_id": names[0], "question": "Count to two billion.", "evidence": "", "SQL": SLOW, "difficulty": "challenging"}]
    inner = path.parent / "dev_databases.zip"
    with zipfile.ZipFile(inner, "w") as zipped:
        for name in names:
            database = path.parent / f"{name}.sqlite"
            db = sqlite3.connect(database)
            db.executescript("CREATE TABLE member (id INTEGER PRIMARY KEY, name TEXT); INSERT INTO member VALUES (1, 'Lea'), (2, 'Ana');")
            db.commit()
            db.close()
            zipped.write(database, f"dev_databases/{name}/{name}.sqlite")
    with zipfile.ZipFile(path, "w") as zipped:
        zipped.writestr("dev_20240627/dev.json", json.dumps(questions))
        zipped.write(inner, "dev_20240627/dev_databases.zip")
    return path


def test_the_bird_databases_are_taken_out_of_the_zip_inside_the_zip(tmp_path):
    found = fetch.extract_bird(bird_zip(tmp_path / "dev.zip"), tmp_path / "dev")
    assert found["questions"] == 3 and found["databases"] == 1
    assert sorted(p.name for p in (tmp_path / "dev").iterdir()) == ["database", "dev.json", "extracted.json"]  # the inner zip is deleted
    assert sorted(p.name for p in (tmp_path / "dev" / "database").iterdir()) == ["club.sqlite"]
    (tmp_path / "bad").mkdir()
    with pytest.raises(RuntimeError, match="not plain names"):
        fetch.extract_bird(bird_zip(tmp_path / "bad" / "dev.zip", names=("club-2",)), tmp_path / "dev2")


def test_bird_questions_keep_the_hint_and_a_slow_gold_query_is_stopped(tmp_path, monkeypatch):
    monkeypatch.setattr(pipeline, "CACHE", tmp_path / "cache")
    fetch.extract_bird(bird_zip(tmp_path / "dev.zip"), tmp_path / "dev")
    summary = bird_tasks.build(tmp_path / "dev", tmp_path / "out", max_rows=20, zip_sha256="abc1234567")
    assert summary["dropped"] == {"the gold query takes longer than 5 seconds": 1} and summary["databases"]["club"] == {"questions": 3, "kept": 2, "ordered": 1}
    kept = [json.loads(line) for line in (tmp_path / "out" / "tasks" / "club.jsonl").read_text().splitlines()]
    assert [k["id"] for k in kept] == ["club-0000", "club-0001"] and kept[1]["answer"] == [["Ana"], ["Lea"]] and kept[1]["check"]["ordered"]
    assert "\nHint: a member is a row of member\n" in kept[0]["task"] and "Hint" not in kept[1]["task"]
    assert kept[0]["source_repo"] == "bird-dev@abc1234" and kept[0]["provenance"]["difficulty"] == "simple"
    assert not list((tmp_path / "cache" / "envs").glob("examples-bird-club-*"))
    assert spider.databases(tmp_path / "out" / "tasks", tmp_path / "dev")[0]["file"] == tmp_path / "dev" / "database" / "club.sqlite"
    assert "| the gold query takes longer than 5 seconds | 1 |" in bird_tasks.report(summary, 20)


def test_bird_runs_never_become_training_data():
    match = data.RUN.match("qwen3-32b-tools-bird1-formula_1-sql-repair.jsonl.gz")
    assert match["set"] == spider.SETS["bird"]["tag"] and match["set"] not in ["bench2", "aimed1", "db1"]


MBPP_PROBLEM = {"task_id": 11, "text": "Write a function to count the nodes of a tree.", "code": "", "test_setup_code": "root = Node(1, [Node(2, [])])",
                "test_list": ["assert count(root) == 2", "assert count(Node(3, [])) == 1", "assert count(Node(1, [root])) == 3"], "challenge_test_list": []}


def test_an_mbpp_program_is_the_code_then_the_setup_then_the_tests(tmp_path, monkeypatch):
    prompt = mbpp.ask(MBPP_PROBLEM)
    assert prompt.startswith("You are an expert Python programmer, and here is your task: Write a function") and "assert count(root) == 2\nassert count(Node(3" in prompt
    code = "class Node:\n    def __init__(self, value, children):\n        self.children = children\n\ndef count(node):\n    return 1 + sum(count(c) for c in node.children)\n"
    program = mbpp.program(MBPP_PROBLEM, code)
    assert program.index("class Node") < program.index("root = Node(1") < program.index("assert count(root)")
    monkeypatch.setattr(pipeline, "CACHE", tmp_path / "cache")
    ran = humaneval.run_programs([program, mbpp.program(MBPP_PROBLEM, code.replace("1 +", "2 +"))], "mbpp-test", seconds=3)
    assert [r["status"] for r in ran] == ["passed", "failed"]


def test_only_mbpp_test_problems_are_read(tmp_path):
    path = tmp_path / "mbpp.jsonl"
    path.write_text("".join(json.dumps({**MBPP_PROBLEM, "task_id": i}) + "\n" for i in (511, 3, 510, 11)))
    assert [p["task_id"] for p in mbpp.problems(path)] == [11, 510]


def test_the_report_has_a_column_for_each_public_benchmark():
    found = {"bird": {"qwen3-4b": {"a": False, "b": False}, "qwen3-4b-sft1": {"a": True, "b": False}}, "mbpp": {"qwen3-4b": {"11": True}}}
    text = report.report(report.rows(found))
    assert "| Model | Spider dev | Only base / only trained | BIRD dev | Only base / only trained | HumanEval |" in text
    assert "| `qwen3-4b-sft1` | not run |  | 1 of 2 (50%) | 0 / 1, p = 1 | not run |  | not run |  |" in text
    assert "| `qwen3-4b` | sft1 | 1 | not run | 50% (50% to 50%) | not run | not run |" in text
