"""Score a model on BIRD's dev questions with the SQL tool.

    uv run a4a bird-benchmark --model qwen3-4b --base-url http://127.0.0.1:18004/v1 [--parallel 4] [--only database ...]

The same as `a4a spider-benchmark`, on the questions of `a4a bird-tasks`: per database, `a4a run-model` answers
with the read-only `run_sql` tool in a sandbox that holds a copy of the database, one run per model.

Writes out/downstream/bird/benchmark-<model>.json and .md; the runs are out/runs/<model>-tools-bird1-<database>-sql-repair.jsonl.
`a4a train-data` reads only the tags it is given, so these runs never become training data.
"""

from a4a.downstream import spider


def main() -> None:
    spider.main("bird", __doc__)


if __name__ == "__main__":
    main()
