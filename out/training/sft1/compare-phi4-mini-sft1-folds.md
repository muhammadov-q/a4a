# Before and after training, over 3 folds: `phi4-mini` and the model trained for each fold

Every test source is scored with the model of its fold, whose training data did not include it.

| Fold | Training data | Examples | Trained model | Test sources |
| --- | --- | --- | --- | --- |
| 1 | `sft1` | 997 | `phi4-mini-sft1` | chinook, dateutil__dateutil, pallets__werkzeug |
| 2 | `sft1-f2` | 801 | `phi4-mini-sft1-f2` | more-itertools__more-itertools, networkx__networkx, pypa__packaging, sakila |
| 3 | `sft1-f3` | 1122 | `phi4-mini-sft1-f3` | northwind, pallets__jinja, sybrenstuvel__python-rsa |

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | phi4-mini | trained | Only phi4-mini | Only trained | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 118 | 4.0 (3%) (4, 4, 4) | 4.3 (4%) (5, 4, 4) | 3 | 4 | 1 |
| Database questions | SQL tool | 118 | 3.0 (3%) (4, 3, 2) | 103.0 (87%) (103, 103, 103) | 1 | 100 | 8e-29 |
| Documentation questions | no tool | 120 | 44.7 (37%) (45, 45, 44) | 50.0 (42%) (52, 47, 51) | 15 | 22 | 0.32 |
| Documentation questions | Python tool | 120 | 56.7 (47%) (58, 56, 56) | 47.3 (39%) (47, 46, 49) | 31 | 20 | 0.16 |
| Documentation questions | Python tool + reference (elements used) | 120 | 63.7 (53%) (63, 62, 66) | 76.0 (63%) (73, 76, 79) | 19 | 29 | 0.19 |
| Documentation questions | Python tool + reference (search) | 120 | 56.3 (47%) (55, 55, 59) | 66.0 (55%) (66, 64, 68) | 16 | 27 | 0.13 |
| Aimed questions | no tool | 62 | 18.0 (29%) (18, 18, 18) | 25.0 (40%) (26, 25, 24) | 4 | 12 | 0.077 |
| Aimed questions | Python tool | 62 | 24.0 (39%) (23, 24, 25) | 23.3 (38%) (21, 24, 25) | 12 | 10 | 0.83 |
| Aimed questions | Python tool + reference (elements used) | 62 | 25.3 (41%) (25, 26, 25) | 36.0 (58%) (35, 37, 36) | 7 | 17 | 0.064 |
| Aimed questions | Python tool + reference (search) | 62 | 17.0 (27%) (17, 17, 17) | 32.0 (52%) (29, 34, 33) | 8 | 20 | 0.036 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | phi4-mini | 0% | 0 | 0% | 0% | 4% | 0% |
| Database questions | no tool | trained | 0% | 0 | 0% | 0% | 40% | 0% |
| Database questions | SQL tool | phi4-mini | 0% | 0 | 0% | 0% | 38% | 0% |
| Database questions | SQL tool | trained | 100% | 4.59 | 8% | 0% | 2% | 9% |
| Documentation questions | no tool | phi4-mini | 0% | 0 | 0% | 0% | 8% | 0% |
| Documentation questions | no tool | trained | 0% | 0 | 0% | 0% | 57% | 0% |
| Documentation questions | Python tool | phi4-mini | 0% | 0 | 0% | 0% | 86% | 0% |
| Documentation questions | Python tool | trained | 92% | 13.85 | 33% | 0% | 11% | 32% |
| Documentation questions | Python tool + reference (elements used) | phi4-mini | 0% | 0 | 0% | 0% | 48% | 0% |
| Documentation questions | Python tool + reference (elements used) | trained | 87% | 6.66 | 15% | 0% | 24% | 14% |
| Documentation questions | Python tool + reference (search) | phi4-mini | 0% | 0 | 0% | 0% | 32% | 0% |
| Documentation questions | Python tool + reference (search) | trained | 89% | 9.73 | 22% | 0% | 23% | 22% |
| Aimed questions | no tool | phi4-mini | 0% | 0 | 0% | 0% | 11% | 0% |
| Aimed questions | no tool | trained | 0% | 0 | 0% | 0% | 66% | 0% |
| Aimed questions | Python tool | phi4-mini | 0% | 0 | 0% | 0% | 90% | 0% |
| Aimed questions | Python tool | trained | 83% | 12.54 | 30% | 0% | 29% | 28% |
| Aimed questions | Python tool + reference (elements used) | phi4-mini | 0% | 0 | 0% | 0% | 69% | 0% |
| Aimed questions | Python tool + reference (elements used) | trained | 94% | 8.83 | 20% | 0% | 13% | 20% |
| Aimed questions | Python tool + reference (search) | phi4-mini | 0% | 0 | 0% | 0% | 41% | 0% |
| Aimed questions | Python tool + reference (search) | trained | 97% | 10.65 | 26% | 0% | 14% | 24% |
