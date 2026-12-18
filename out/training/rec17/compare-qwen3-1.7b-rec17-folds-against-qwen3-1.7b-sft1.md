# Before and after training, over 3 folds: two models for each fold

Every test source is scored with the model of its fold, whose training data did not include it.

| Fold | Training data | Examples | Before | Trained model | Test sources |
| --- | --- | --- | --- | --- | --- |
| 1 | `rec17` | 1067 | `qwen3-1.7b-sft1` | `qwen3-1.7b-rec17` | chinook, dateutil__dateutil, pallets__werkzeug |
| 2 | `rec17-f2` | 857 | `qwen3-1.7b-sft1-f2` | `qwen3-1.7b-rec17-f2` | more-itertools__more-itertools, networkx__networkx, pypa__packaging, sakila |
| 3 | `rec17-f3` | 1196 | `qwen3-1.7b-sft1-f3` | `qwen3-1.7b-rec17-f3` | northwind, pallets__jinja, sybrenstuvel__python-rsa |

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | before | trained | Only before | Only trained | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 118 | 1.0 (1%) (1, 1, 1) | 6.0 (5%) (6, 6, 6) | 0 | 5 | 0.062 |
| Database questions | SQL tool | 118 | 105.7 (90%) (106, 106, 105) | 104.7 (89%) (105, 104, 105) | 3 | 2 | 1 |
| Documentation questions | no tool | 120 | 49.0 (41%) (49, 49, 49) | 53.0 (44%) (53, 53, 53) | 7 | 11 | 0.48 |
| Documentation questions | Python tool | 120 | 52.0 (43%) (53, 52, 51) | 54.0 (45%) (55, 54, 53) | 9 | 11 | 0.82 |
| Documentation questions | Python tool + reference (elements used) | 120 | 71.7 (60%) (72, 73, 70) | 73.3 (61%) (73, 73, 74) | 13 | 14 | 1 |
| Documentation questions | Python tool + reference (search) | 120 | 72.0 (60%) (71, 72, 73) | 68.3 (57%) (69, 68, 68) | 7 | 5 | 0.77 |
| Aimed questions | no tool | 62 | 14.0 (23%) (14, 14, 14) | 17.0 (27%) (17, 17, 17) | 3 | 6 | 0.51 |
| Aimed questions | Python tool | 62 | 20.7 (33%) (21, 19, 22) | 27.3 (44%) (27, 27, 28) | 4 | 10 | 0.18 |
| Aimed questions | Python tool + reference (elements used) | 62 | 36.7 (59%) (36, 37, 37) | 33.7 (54%) (33, 34, 34) | 7 | 4 | 0.55 |
| Aimed questions | Python tool + reference (search) | 62 | 32.7 (53%) (32, 33, 33) | 27.3 (44%) (27, 28, 27) | 10 | 5 | 0.3 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | before | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | no tool | trained | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | before | 98% | 3.54 | 6% | 2% | 2% | 8% |
| Database questions | SQL tool | trained | 100% | 4.76 | 10% | 0% | 2% | 9% |
| Documentation questions | no tool | before | 0% | 0 | 0% | 0% | 5% | 0% |
| Documentation questions | no tool | trained | 0% | 0 | 0% | 0% | 3% | 0% |
| Documentation questions | Python tool | before | 97% | 10.01 | 58% | 1% | 9% | 15% |
| Documentation questions | Python tool | trained | 97% | 11.43 | 57% | 0% | 6% | 13% |
| Documentation questions | Python tool + reference (elements used) | before | 96% | 6.68 | 32% | 1% | 6% | 11% |
| Documentation questions | Python tool + reference (elements used) | trained | 98% | 9.58 | 40% | 0% | 6% | 13% |
| Documentation questions | Python tool + reference (search) | before | 96% | 6.05 | 27% | 1% | 7% | 9% |
| Documentation questions | Python tool + reference (search) | trained | 96% | 11.69 | 41% | 0% | 5% | 16% |
| Aimed questions | no tool | before | 0% | 0 | 0% | 0% | 3% | 0% |
| Aimed questions | no tool | trained | 0% | 0 | 0% | 0% | 2% | 0% |
| Aimed questions | Python tool | before | 100% | 12.98 | 57% | 2% | 9% | 22% |
| Aimed questions | Python tool | trained | 97% | 11.85 | 47% | 0% | 6% | 17% |
| Aimed questions | Python tool + reference (elements used) | before | 100% | 9.35 | 36% | 0% | 3% | 18% |
| Aimed questions | Python tool + reference (elements used) | trained | 100% | 12.3 | 36% | 0% | 1% | 22% |
| Aimed questions | Python tool + reference (search) | before | 98% | 9.92 | 32% | 0% | 7% | 19% |
| Aimed questions | Python tool + reference (search) | trained | 100% | 15.11 | 46% | 0% | 6% | 24% |
