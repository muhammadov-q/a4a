# Before and after training, over 3 folds: `qwen3-4b` and the model trained for each fold

Every test source is scored with the model of its fold, whose training data did not include it.

| Fold | Training data | Examples | Trained model | Test sources |
| --- | --- | --- | --- | --- |
| 1 | `rec4` | 1040 | `qwen3-4b-rec4` | chinook, dateutil__dateutil, pallets__werkzeug |
| 2 | `rec4-f2` | 823 | `qwen3-4b-rec4-f2` | more-itertools__more-itertools, networkx__networkx, pypa__packaging, sakila |
| 3 | `rec4-f3` | 1161 | `qwen3-4b-rec4-f3` | northwind, pallets__jinja, sybrenstuvel__python-rsa |

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-4b | trained | Only qwen3-4b | Only trained | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 118 | 16.3 (14%) (16, 16, 17) | 19.7 (17%) (19, 20, 20) | 1 | 4 | 0.38 |
| Database questions | SQL tool | 118 | 97.3 (82%) (97, 97, 98) | 115.7 (98%) (115, 117, 115) | 0 | 18 | 7.6e-06 |
| Documentation questions | no tool | 120 | 48.7 (41%) (49, 48, 49) | 59.0 (49%) (59, 59, 59) | 5 | 15 | 0.041 |
| Documentation questions | Python tool | 120 | 68.7 (57%) (69, 67, 70) | 63.7 (53%) (64, 64, 63) | 20 | 15 | 0.5 |
| Documentation questions | Python tool + reference (elements used) | 120 | 89.3 (74%) (89, 89, 90) | 95.7 (80%) (95, 97, 95) | 7 | 13 | 0.26 |
| Documentation questions | Python tool + reference (search) | 120 | 81.0 (68%) (81, 81, 81) | 95.0 (79%) (96, 95, 94) | 7 | 22 | 0.0081 |
| Aimed questions | no tool | 62 | 23.0 (37%) (23, 23, 23) | 29.7 (48%) (29, 30, 30) | 2 | 8 | 0.11 |
| Aimed questions | Python tool | 62 | 31.7 (51%) (32, 31, 32) | 32.7 (53%) (33, 32, 33) | 3 | 4 | 1 |
| Aimed questions | Python tool + reference (elements used) | 62 | 51.0 (82%) (50, 51, 52) | 54.7 (88%) (55, 55, 54) | 3 | 8 | 0.23 |
| Aimed questions | Python tool + reference (search) | 62 | 42.0 (68%) (42, 43, 41) | 48.3 (78%) (48, 49, 48) | 2 | 8 | 0.11 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | no tool | trained | 0% | 0 | 0% | 0% | 4% | 0% |
| Database questions | SQL tool | qwen3-4b | 100% | 1.18 | 0% | 0% | 3% | 0% |
| Database questions | SQL tool | trained | 100% | 1.36 | 2% | 0% | 0% | 1% |
| Documentation questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Documentation questions | no tool | trained | 0% | 0 | 0% | 0% | 0% | 0% |
| Documentation questions | Python tool | qwen3-4b | 99% | 7.06 | 21% | 13% | 22% | 12% |
| Documentation questions | Python tool | trained | 98% | 8.38 | 31% | 1% | 2% | 16% |
| Documentation questions | Python tool + reference (elements used) | qwen3-4b | 100% | 4.08 | 10% | 4% | 5% | 7% |
| Documentation questions | Python tool + reference (elements used) | trained | 99% | 4.19 | 11% | 1% | 1% | 7% |
| Documentation questions | Python tool + reference (search) | qwen3-4b | 100% | 4.57 | 13% | 4% | 6% | 7% |
| Documentation questions | Python tool + reference (search) | trained | 100% | 4.4 | 11% | 0% | 1% | 8% |
| Aimed questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Aimed questions | no tool | trained | 0% | 0 | 0% | 0% | 2% | 0% |
| Aimed questions | Python tool | qwen3-4b | 98% | 5.02 | 17% | 4% | 32% | 6% |
| Aimed questions | Python tool | trained | 98% | 7.02 | 19% | 2% | 4% | 11% |
| Aimed questions | Python tool + reference (elements used) | qwen3-4b | 100% | 3.9 | 7% | 2% | 3% | 5% |
| Aimed questions | Python tool + reference (elements used) | trained | 100% | 3.88 | 8% | 0% | 0% | 6% |
| Aimed questions | Python tool + reference (search) | qwen3-4b | 100% | 5.14 | 14% | 6% | 13% | 9% |
| Aimed questions | Python tool + reference (search) | trained | 100% | 5.44 | 12% | 0% | 2% | 10% |
