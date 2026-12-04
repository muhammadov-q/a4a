import json
import sys

import pytest

from a4a.evaluation.run_model import REMINDER
from a4a.traces.format import SCHEMA, write_traces
from a4a.training import compare as compare_module, data
from a4a.training.compare import compare, stuck
from a4a.training.data import examples_of, per_element, split_sources, teacher_runs

TOOLS = [{"type": "function", "function": {"name": "run_python", "description": "Run Python.", "parameters": {"type": "object", "properties": {"code": {"type": "string"}}}}}]
SYSTEM, USER = {"role": "system", "content": "You solve tasks."}, {"role": "user", "content": "What is 1 + 1?"}


def call(code: str, i: int) -> dict:
    return {"role": "assistant", "content": "", "tool_calls": [{"id": f"c{i}", "type": "function", "function": {"name": "run_python", "arguments": json.dumps({"code": code})}}]}


def trace(passed: bool = True, reminded: bool = False) -> dict:
    """A run of three requests: a call written as text that fails, a call that works, and the answer."""
    first, second = call("1/0", 0), call("1 + 1", 1)
    history = [SYSTEM, USER, first, {"role": "tool", "tool_call_id": "c0", "content": "Error executing tool run_python: ZeroDivisionError"}]
    later = [*history, second, {"role": "tool", "tool_call_id": "c1", "content": "2"}] + ([{"role": "assistant", "content": "two"}, {"role": "user", "content": REMINDER}] if reminded else [])
    requests = [{"messages": [SYSTEM, USER], "tool_list_id": "t", "response": {"role": "assistant", "content": '{"name": "run_python", "arguments": {"code": "1/0"}}'}},
                {"messages": history, "tool_list_id": "t", "response": {**second, "refusal": None}},
                {"messages": later, "tool_list_id": "t", "response": {"role": "assistant", "content": "<think>easy</think>\n2"}}]
    return {"task_id": "q1", "tool_lists": {"t": TOOLS}, "requests": requests, "outcome": {"passed": passed}}


def test_every_step_of_a_passed_run_is_an_example_and_a_call_written_as_text_is_learned_as_a_real_call():
    found, why = examples_of(trace())
    assert why == "" and [e["step"] for e in found] == [0, 1, 2] and all(e["tools"] == TOOLS and e["steps"] == 3 for e in found)
    assert found[0]["target"]["tool_calls"][0]["function"]["arguments"] == json.dumps({"code": "1/0"}) and found[0]["target"]["content"] == ""
    assert [e["failed"] for e in found] == [True, False, False]  # the first call came back as an error; the later steps still show it
    assert found[1]["messages"][-1]["content"].startswith("Error") and "refusal" not in found[1]["target"]
    assert found[2]["target"] == {"role": "assistant", "content": "2"}  # reasoning left in the text is dropped, as the harness does


def test_a_run_with_a_wrong_answer_or_the_reminder_gives_no_example():
    assert examples_of(trace(passed=False)) == ([], "runs with a wrong answer")
    assert examples_of(trace(reminded=True)) == ([], "runs that needed the reminder")


def test_the_split_keeps_a_share_of_each_kind_for_the_test_and_is_repeatable():
    sources = {**{f"repo{i}": "repository" for i in range(7)}, **{f"db{i}": "database" for i in range(3)}}
    split = split_sources(sources, 0.3, seed=1)
    assert split == split_sources(sources, 0.3, seed=1)
    assert sorted(split["test"] + split["train"]) == sorted(sources) and not set(split["test"]) & set(split["train"])
    assert sum(sources[s] == "repository" for s in split["test"]) == 2 and sum(sources[s] == "database" for s in split["test"]) == 1


def test_with_folds_every_source_is_tested_once_and_fold_1_is_the_plain_split():
    sources = {**{f"repo{i}": "repository" for i in range(7)}, **{f"db{i}": "database" for i in range(3)}}
    folds = [split_sources(sources, 0.3, seed=1, folds=3, fold=f) for f in (1, 2, 3)]
    assert folds[0] == split_sources(sources, 0.3, seed=1)
    assert sorted(s for fold in folds for s in fold["test"]) == sorted(sources)
    assert all(sum(sources[s] == "database" for s in fold["test"]) == 1 for fold in folds)


def test_only_the_teachers_runs_with_one_tool_and_the_repairing_harness_are_read(tmp_path):
    for name in ("qwen3-32b-tools-bench2-pypa__packaging-python-repair-r2", "qwen3-8b-tools-db1-chinook-sql-repair", "qwen3-8b-tools-bench2-pypa__packaging-python",
                 "qwen3-8b-none-bench2-pypa__packaging", "qwen3-1.7b-tools-bench2-pypa__packaging-python-repair", "qwen3-8b-tools-other1-pypa__packaging-python-repair"):
        (tmp_path / f"{name}.jsonl.gz").write_bytes(b"")
    found = [(stem, kind, set_name, model) for stem, kind, set_name, model, _ in teacher_runs(["qwen3-32b", "qwen3-8b"], ["bench2", "db1"], tmp_path)]
    assert found == [("pypa__packaging", "repository", "bench2", "qwen3-32b"), ("chinook", "database", "db1", "qwen3-8b")]


def test_the_comparison_adds_up_the_test_sources_each_with_its_own_trained_model_and_pairs_the_questions_of_the_first_run(monkeypatch):
    def answers(passed: list[bool], calls: int = 1) -> list[dict]:
        return [{"id": f"q{i}", "passed": ok, "tool_calls": calls, "finish": "answered"} for i, ok in enumerate(passed)]

    saved = {("base", "python", "bench2", "a"): [answers([True, False, False]), answers([True, True, False])],
             ("trained", "python", "bench2", "a"): [answers([True, True, True]), answers([True, True, True])],
             ("base", "python", "bench2", "b"): [answers([False])], ("fold2", "python", "bench2", "b"): [answers([True]), answers([True])],
             ("trained", "python", "bench2", "b"): [answers([False]), answers([False])]}  # source b is in another fold: its own model is scored
    monkeypatch.setattr(compare_module, "saved_runs", lambda model, condition, tag, stem, no_repeat=False: saved.get((model, condition, tag, stem), []))
    test = {"a": {"kind": "repository", "questions": {"tasks": 3, "tasks-aimed": 2}}, "b": {"kind": "repository", "questions": {"tasks": 1}}}
    [row] = compare(test, {"a": "base", "b": "base"}, {"a": "trained", "b": "fold2"})  # the aimed questions and the runs without a tool have no runs, so no row
    assert (row["questions_set"], row["condition"], row["questions"], row["sources"]) == ("Documentation questions", "python", 4, ["a", "b"])
    assert row["right"] == {"base": [1], "trained": [4]}  # one run: source b has only one run of the base model
    assert (row["only_base"], row["only_trained"]) == (0, 3) and row["habits"]["trained"]["called_the_tool"] == 1.0


def test_a_model_is_stuck_when_it_sends_the_same_call_three_times_in_a_row():
    same, other = {"tool": "run_python", "arguments": "{\"code\": \"1/0\"}"}, {"tool": "run_python", "arguments": "{\"code\": \"1\"}"}
    assert stuck({"trace": [other, same, same, same]}) and not stuck({"trace": [same, same, other, same]}) and not stuck({})


def test_a_failed_state_is_the_conversation_right_after_the_first_failed_call_and_never_after_the_reminder():
    from a4a.training.recovery import failed_state

    run = trace()
    assert failed_state(run) == run["requests"][1]["messages"] and failed_state(run)[-1]["content"].startswith("Error")
    reminded = trace(reminded=True)
    reminded["requests"][1]["messages"] = [*reminded["requests"][1]["messages"][:2], {"role": "user", "content": REMINDER}, *reminded["requests"][1]["messages"][2:]]
    assert failed_state(reminded) is None
    clean = trace()
    clean["requests"][1]["messages"][-1] = {"role": "tool", "tool_call_id": "c0", "content": "2"}
    clean["requests"][2]["messages"][3] = clean["requests"][1]["messages"][-1]
    assert failed_state(clean) is None


SQL = [{"type": "function", "function": {"name": "run_sql", "description": "Run SQL.", "parameters": {"type": "object", "properties": {"query": {"type": "string"}}}}}]


def exercise(database: str, number: int, template: str, table: str, column: str | None = None) -> dict:
    sql = f'SELECT COUNT(DISTINCT "{column}") FROM "{table}"' if column else f'SELECT COUNT(*) FROM "{table}"'
    return {"id": f"{database}-{number:03d}", "database": database, "template": template, "sql": sql, "answer": 1, "uses": [table] + ([f"{table}.{column}"] if column else [])}


def database_exercises(database: str) -> list[dict]:
    """Three questions about `item`, one about `owner`, and one about `log`, which no teacher gets right."""
    return [exercise(database, 1, "rows", "item"), exercise(database, 2, "distinct", "item", "name"), exercise(database, 3, "distinct", "item", "price"),
            exercise(database, 4, "rows", "owner"), exercise(database, 5, "rows", "log")]


def sql_run(task_id: str, teacher: str, passed: bool) -> dict:
    """One query, then the answer: two requests."""
    ask = {"role": "user", "content": f"Answer question {task_id}."}
    query = {"role": "assistant", "content": "", "tool_calls": [{"id": "c0", "type": "function", "function": {"name": "run_sql", "arguments": json.dumps({"query": f"{teacher} {task_id}"})}}]}
    history = [SYSTEM, ask, query, {"role": "tool", "tool_call_id": "c0", "content": "[[1]]"}]
    return {"schema": SCHEMA, "task_id": task_id, "tool_lists": {"t": SQL}, "outcome": {"passed": passed},
            "requests": [{"messages": [SYSTEM, ask], "tool_list_id": "t", "response": query}, {"messages": history, "tool_list_id": "t", "response": {"role": "assistant", "content": "1"}}]}


@pytest.fixture
def databases(tmp_path, monkeypatch):
    """Three databases with exercises, questions and the runs of both teachers, and train-data pointed at them."""
    names = ["harbor", "market", "school"]
    for folder in ("exercises", "tasks", "traces"):
        (tmp_path / folder).mkdir()
    for name in names:
        made = database_exercises(name)
        (tmp_path / "exercises" / f"{name}.jsonl").write_text("".join(json.dumps(e) + "\n" for e in made))
        (tmp_path / "tasks" / f"{name}.jsonl").write_text("{}\n" * 4)
        for teacher in ("qwen3-32b", "qwen3-8b"):
            write_traces(tmp_path / "traces" / f"{teacher}-tools-pt1-{name}-sql-repair.jsonl.gz", [sql_run(e["id"], teacher, e["uses"] != ["log"]) for e in made])
    monkeypatch.setattr(data, "OUT", tmp_path / "training")
    monkeypatch.setattr(data, "EXERCISES", tmp_path / "exercises")
    monkeypatch.setattr(data, "QUESTIONS", {"database": [tmp_path / "tasks"], "repository": []})
    runs = data.teacher_runs
    monkeypatch.setattr(data, "teacher_runs", lambda teachers, sets: runs(teachers, sets, tmp_path / "traces"))
    test = split_sources(dict.fromkeys(names, "database"), 0.3, seed=1)["test"]
    return tmp_path, test


def train_data(monkeypatch, *arguments) -> None:
    monkeypatch.setattr(sys, "argv", ["train-data", "--sets", "pt1", *arguments])
    data.main()


def test_per_element_keeps_at_most_k_questions_of_each_table_and_lists_every_table(tmp_path):
    (tmp_path / "harbor.jsonl").write_text("".join(json.dumps(e) + "\n" for e in database_exercises("harbor")))
    asked = {"harbor": {"harbor-001", "harbor-002", "harbor-003", "harbor-004"}}
    one, two = (per_element(asked, k, seed=1, exercises=tmp_path) for k in (1, 2))
    assert list(one["harbor"]) == ["item", "log", "owner"] and one["harbor"]["log"] == {"available": [], "kept": []}  # a table without a question is shown
    assert one["harbor"]["item"]["available"] == ["harbor-001", "harbor-002", "harbor-003"] and len(one["harbor"]["item"]["kept"]) == 1
    assert set(one["harbor"]["item"]["kept"]) < set(two["harbor"]["item"]["kept"]) and two["harbor"]["owner"]["kept"] == ["harbor-004"]
    with pytest.raises(ValueError, match="no verified exercise for harbor-009"):
        per_element({"harbor": {"harbor-009"}}, 1, seed=1, exercises=tmp_path)


def test_train_data_per_element_keeps_every_step_of_a_chosen_question_and_leaves_the_test_source_alone(databases, monkeypatch):
    root, test = databases
    for k in (1, 2):
        train_data(monkeypatch, "--name", f"pt1-k{k}", "--per-element", str(k))
    one, two = (json.loads((root / "training" / f"pt1-k{k}" / "split.json").read_text()) for k in (1, 2))
    trained = sorted(set(one["train"]))
    assert list(one["test"]) == test and test[0] not in trained and one["test"][test[0]]["questions"] == {"tasks": 4}
    assert one["per_element"] == 1 and one["questions"] == 2 * len(trained) and one["examples"] == 8 * len(trained)  # 2 tables with a question, 2 steps from 2 teachers
    for stem in trained:
        assert one["elements"][stem] == {"item": {"questions": 1, "of": 3, "examples": 4}, "log": {"questions": 0, "of": 0, "examples": 0}, "owner": {"questions": 1, "of": 1, "examples": 4}}
        assert two["elements"][stem]["item"] == {"questions": 2, "of": 3, "examples": 8} and one["per_source"][stem]["questions"] == 2
    examples = [json.loads(line)["meta"] for line in (root / "training" / "pt1-k1" / "train.jsonl").read_text().splitlines()]
    steps = {}
    for meta in examples:
        steps.setdefault((meta["source"], meta["task_id"]), set()).add((meta["teacher"], meta["step"]))
    assert all(found == {(t, s) for t in ("qwen3-32b", "qwen3-8b") for s in (0, 1)} for found in steps.values())  # a chosen question keeps all its steps
    more = {(json.loads(line)["meta"]["source"], json.loads(line)["meta"]["task_id"]) for line in (root / "training" / "pt1-k2" / "train.jsonl").read_text().splitlines()}
    assert set(steps) < more  # the questions of K = 1 are among those of K = 2
    assert one["dropped"]["questions over the limit per table"] == 2 * len(trained) and "## Questions per table (at most 1)" in (root / "training" / "pt1-k1" / "report.md").read_text()
    train_data(monkeypatch, "--name", "pt1-all")
    everything = json.loads((root / "training" / "pt1-all" / "split.json").read_text())
    assert everything["examples"] == 16 * len(trained) and "elements" not in everything and "per_element" not in everything  # without the option nothing changes


@pytest.mark.parametrize("arguments", [["--name", "pt1", "--per-element", "2"], ["--name", "pt1-k22", "--per-element", "2"], ["--name", "pt1-k0", "--per-element", "0"]])
def test_train_data_per_element_needs_k_in_the_name(databases, monkeypatch, arguments):
    with pytest.raises(SystemExit):
        train_data(monkeypatch, *arguments)
    assert not (databases[0] / "training").exists()


def test_train_data_per_element_refuses_runs_of_repositories(databases, monkeypatch):
    root, _ = databases
    for name in ("alpha__one", "beta__two", "gamma__three"):
        write_traces(root / "traces" / f"qwen3-32b-tools-pt1-{name}-python-repair.jsonl.gz", [])
    with pytest.raises(SystemExit):
        train_data(monkeypatch, "--name", "pt1-k1", "--per-element", "1")
