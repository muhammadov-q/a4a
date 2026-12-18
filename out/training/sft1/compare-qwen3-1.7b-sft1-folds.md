# Before and after training, over 3 folds: `qwen3-1.7b` and the model trained for each fold

Every test source is scored with the model of its fold, whose training data did not include it.

| Fold | Training data | Examples | Trained model | Test sources |
| --- | --- | --- | --- | --- |
| 1 | `sft1` | 997 | `qwen3-1.7b-sft1` | chinook, dateutil__dateutil, pallets__werkzeug |
| 2 | `sft1-f2` | 801 | `qwen3-1.7b-sft1-f2` | more-itertools__more-itertools, networkx__networkx, pypa__packaging, sakila |
| 3 | `sft1-f3` | 1122 | `qwen3-1.7b-sft1-f3` | northwind, pallets__jinja, sybrenstuvel__python-rsa |

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-1.7b | trained | Only qwen3-1.7b | Only trained | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 118 | 2.0 (2%) (2, 2, 2) | 1.0 (1%) (1, 1, 1) | 2 | 1 | 1 |
| Database questions | SQL tool | 118 | 52.0 (44%) (51, 50, 55) | 105.7 (90%) (106, 106, 105) | 2 | 57 | 6.1e-15 |
| Documentation questions | no tool | 120 | 32.7 (27%) (32, 33, 33) | 49.0 (41%) (49, 49, 49) | 2 | 19 | 0.00022 |
| Documentation questions | Python tool | 120 | 41.7 (35%) (41, 43, 41) | 52.0 (43%) (53, 52, 51) | 11 | 23 | 0.058 |
| Documentation questions | Python tool + reference (elements used) | 120 | 39.0 (32%) (38, 40, 39) | 71.7 (60%) (72, 73, 70) | 9 | 43 | 2e-06 |
| Documentation questions | Python tool + reference (search) | 120 | 38.0 (32%) (38, 37, 39) | 72.0 (60%) (71, 72, 73) | 5 | 38 | 2.5e-07 |
| Aimed questions | no tool | 62 | 11.0 (18%) (11, 11, 11) | 14.0 (23%) (14, 14, 14) | 3 | 6 | 0.51 |
| Aimed questions | Python tool | 62 | 21.3 (34%) (21, 21, 22) | 20.7 (33%) (21, 19, 22) | 10 | 10 | 1 |
| Aimed questions | Python tool + reference (elements used) | 62 | 29.7 (48%) (31, 29, 29) | 36.7 (59%) (36, 37, 37) | 9 | 14 | 0.4 |
| Aimed questions | Python tool + reference (search) | 62 | 20.3 (33%) (20, 22, 19) | 32.7 (53%) (32, 33, 33) | 7 | 19 | 0.029 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 29% | 0% |
| Database questions | no tool | trained | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-1.7b | 100% | 2.53 | 5% | 4% | 58% | 3% |
| Database questions | SQL tool | trained | 98% | 3.54 | 6% | 2% | 2% | 8% |
| Documentation questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 11% | 0% |
| Documentation questions | no tool | trained | 0% | 0 | 0% | 0% | 5% | 0% |
| Documentation questions | Python tool | qwen3-1.7b | 98% | 8.1 | 50% | 31% | 48% | 11% |
| Documentation questions | Python tool | trained | 97% | 10.01 | 58% | 1% | 9% | 15% |
| Documentation questions | Python tool + reference (elements used) | qwen3-1.7b | 96% | 8.96 | 33% | 23% | 43% | 17% |
| Documentation questions | Python tool + reference (elements used) | trained | 96% | 6.68 | 32% | 1% | 6% | 11% |
| Documentation questions | Python tool + reference (search) | qwen3-1.7b | 95% | 9.35 | 37% | 26% | 51% | 17% |
| Documentation questions | Python tool + reference (search) | trained | 96% | 6.05 | 27% | 1% | 7% | 9% |
| Aimed questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 8% | 0% |
| Aimed questions | no tool | trained | 0% | 0 | 0% | 0% | 3% | 0% |
| Aimed questions | Python tool | qwen3-1.7b | 100% | 6.98 | 44% | 20% | 45% | 9% |
| Aimed questions | Python tool | trained | 100% | 12.98 | 57% | 2% | 9% | 22% |
| Aimed questions | Python tool + reference (elements used) | qwen3-1.7b | 100% | 5.96 | 23% | 14% | 35% | 10% |
| Aimed questions | Python tool + reference (elements used) | trained | 100% | 9.35 | 36% | 0% | 3% | 18% |
| Aimed questions | Python tool + reference (search) | qwen3-1.7b | 98% | 12.69 | 44% | 33% | 45% | 26% |
| Aimed questions | Python tool + reference (search) | trained | 98% | 9.92 | 32% | 0% | 7% | 19% |
