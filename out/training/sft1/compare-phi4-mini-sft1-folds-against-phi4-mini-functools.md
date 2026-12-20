# Before and after training, over 3 folds: `phi4-mini-functools` and the model trained for each fold

Every test source is scored with the model of its fold, whose training data did not include it.

| Fold | Training data | Examples | Trained model | Test sources |
| --- | --- | --- | --- | --- |
| 1 | `sft1` | 997 | `phi4-mini-sft1` | chinook, dateutil__dateutil, pallets__werkzeug |
| 2 | `sft1-f2` | 801 | `phi4-mini-sft1-f2` | more-itertools__more-itertools, networkx__networkx, pypa__packaging, sakila |
| 3 | `sft1-f3` | 1122 | `phi4-mini-sft1-f3` | northwind, pallets__jinja, sybrenstuvel__python-rsa |

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | phi4-mini-functools | trained | Only phi4-mini-functools | Only trained | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 118 | 4.0 (3%) (4, 4, 4) | 4.3 (4%) (5, 4, 4) | 3 | 4 | 1 |
| Database questions | SQL tool | 118 | 16.7 (14%) (17, 16, 17) | 103.0 (87%) (103, 103, 103) | 0 | 86 | 2.6e-26 |
| Documentation questions | Python tool | 120 | 41.0 (34%) (39, 44, 40) | 47.3 (39%) (47, 46, 49) | 20 | 28 | 0.31 |
| Documentation questions | Python tool + reference (search) | 120 | 42.7 (36%) (44, 43, 41) | 66.0 (55%) (66, 64, 68) | 17 | 39 | 0.0046 |
| Aimed questions | Python tool | 62 | 13.0 (21%) (13, 14, 12) | 23.3 (38%) (21, 24, 25) | 8 | 16 | 0.15 |
| Aimed questions | Python tool + reference (search) | 62 | 14.3 (23%) (12, 17, 14) | 32.0 (52%) (29, 34, 33) | 6 | 23 | 0.0023 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | phi4-mini-functools | 0% | 0 | 0% | 0% | 4% | 0% |
| Database questions | no tool | trained | 0% | 0 | 0% | 0% | 40% | 0% |
| Database questions | SQL tool | phi4-mini-functools | 55% | 0.59 | 0% | 0% | 91% | 0% |
| Database questions | SQL tool | trained | 100% | 4.59 | 8% | 0% | 2% | 9% |
| Documentation questions | Python tool | phi4-mini-functools | 39% | 0.45 | 0% | 1% | 95% | 0% |
| Documentation questions | Python tool | trained | 92% | 13.85 | 33% | 0% | 11% | 32% |
| Documentation questions | Python tool + reference (search) | phi4-mini-functools | 25% | 0.31 | 1% | 0% | 98% | 0% |
| Documentation questions | Python tool + reference (search) | trained | 89% | 9.73 | 22% | 0% | 23% | 22% |
| Aimed questions | Python tool | phi4-mini-functools | 34% | 0.41 | 0% | 2% | 97% | 0% |
| Aimed questions | Python tool | trained | 83% | 12.54 | 30% | 0% | 29% | 28% |
| Aimed questions | Python tool + reference (search) | phi4-mini-functools | 28% | 0.46 | 2% | 0% | 97% | 0% |
| Aimed questions | Python tool + reference (search) | trained | 97% | 10.65 | 26% | 0% | 14% | 24% |
