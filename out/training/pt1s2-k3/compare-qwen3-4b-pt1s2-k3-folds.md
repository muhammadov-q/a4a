# Before and after training, over 3 folds: `qwen3-4b` and the model trained for each fold

Every test source is scored with the model of its fold, whose training data did not include it.

| Fold | Training data | Examples | Trained model | Test sources |
| --- | --- | --- | --- | --- |
| 1 | `pt1s2-k3` | 306 | `qwen3-4b-pt1s2-k3` | chinook |
| 2 | `pt1s2-k3-f2` | 303 | `qwen3-4b-pt1s2-k3-f2` | northwind |
| 3 | `pt1s2-k3-f3` | 261 | `qwen3-4b-pt1s2-k3-f3` | sakila |

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-4b | trained | Only qwen3-4b | Only trained | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 118 | 16.3 (14%) (16, 16, 17) | 19.7 (17%) (19, 20, 20) | 1 | 4 | 0.38 |
| Database questions | SQL tool | 118 | 97.3 (82%) (97, 97, 98) | 114.0 (97%) (114, 114, 114) | 1 | 18 | 7.6e-05 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | no tool | trained | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-4b | 100% | 1.18 | 0% | 0% | 3% | 0% |
| Database questions | SQL tool | trained | 100% | 1.09 | 0% | 0% | 3% | 0% |
