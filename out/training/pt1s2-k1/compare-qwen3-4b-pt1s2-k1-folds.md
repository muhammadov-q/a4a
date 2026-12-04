# Before and after training, over 3 folds: `qwen3-4b` and the model trained for each fold

Every test source is scored with the model of its fold, whose training data did not include it.

| Fold | Training data | Examples | Trained model | Test sources |
| --- | --- | --- | --- | --- |
| 1 | `pt1s2-k1` | 102 | `qwen3-4b-pt1s2-k1` | chinook |
| 2 | `pt1s2-k1-f2` | 102 | `qwen3-4b-pt1s2-k1-f2` | northwind |
| 3 | `pt1s2-k1-f3` | 88 | `qwen3-4b-pt1s2-k1-f3` | sakila |

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-4b | trained | Only qwen3-4b | Only trained | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 118 | 16.3 (14%) (16, 16, 17) | 11.0 (9%) (11, 11, 11) | 9 | 4 | 0.27 |
| Database questions | SQL tool | 118 | 97.3 (82%) (97, 97, 98) | 108.0 (92%) (108, 108, 108) | 2 | 13 | 0.0074 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | no tool | trained | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-4b | 100% | 1.18 | 0% | 0% | 3% | 0% |
| Database questions | SQL tool | trained | 100% | 1.79 | 5% | 3% | 2% | 2% |
