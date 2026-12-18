# Before and after training, over 3 folds: `qwen3-4b` and the model trained for each fold

Every test source is scored with the model of its fold, whose training data did not include it.

| Fold | Training data | Examples | Trained model | Test sources |
| --- | --- | --- | --- | --- |
| 1 | `sft1` | 997 | `qwen3-4b-sft1` | chinook, dateutil__dateutil, pallets__werkzeug |
| 2 | `sft1-f2` | 801 | `qwen3-4b-sft1-f2` | more-itertools__more-itertools, networkx__networkx, pypa__packaging, sakila |
| 3 | `sft1-f3` | 1122 | `qwen3-4b-sft1-f3` | northwind, pallets__jinja, sybrenstuvel__python-rsa |

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-4b | trained | Only qwen3-4b | Only trained | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 118 | 16.3 (14%) (16, 16, 17) | 19.0 (16%) (19, 19, 19) | 1 | 4 | 0.38 |
| Database questions | SQL tool | 118 | 97.3 (82%) (97, 97, 98) | 114.0 (97%) (114, 114, 114) | 0 | 17 | 1.5e-05 |
| Documentation questions | no tool | 120 | 48.7 (41%) (49, 48, 49) | 49.7 (41%) (50, 50, 49) | 11 | 12 | 1 |
| Documentation questions | Python tool | 120 | 68.7 (57%) (69, 67, 70) | 63.3 (53%) (64, 64, 62) | 19 | 14 | 0.49 |
| Documentation questions | Python tool + reference (elements used) | 120 | 89.3 (74%) (89, 89, 90) | 90.7 (76%) (91, 91, 90) | 8 | 10 | 0.81 |
| Documentation questions | Python tool + reference (search) | 120 | 81.0 (68%) (81, 81, 81) | 90.0 (75%) (91, 91, 88) | 9 | 19 | 0.087 |
| Aimed questions | no tool | 62 | 23.0 (37%) (23, 23, 23) | 28.0 (45%) (28, 28, 28) | 2 | 7 | 0.18 |
| Aimed questions | Python tool | 62 | 31.7 (51%) (32, 31, 32) | 31.3 (51%) (32, 31, 31) | 5 | 5 | 1 |
| Aimed questions | Python tool + reference (elements used) | 62 | 51.0 (82%) (50, 51, 52) | 50.3 (81%) (51, 50, 50) | 2 | 3 | 1 |
| Aimed questions | Python tool + reference (search) | 62 | 42.0 (68%) (42, 43, 41) | 45.0 (73%) (44, 45, 46) | 3 | 5 | 0.73 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | no tool | trained | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-4b | 100% | 1.18 | 0% | 0% | 3% | 0% |
| Database questions | SQL tool | trained | 100% | 2.36 | 3% | 0% | 0% | 3% |
| Documentation questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Documentation questions | no tool | trained | 0% | 0 | 0% | 0% | 1% | 0% |
| Documentation questions | Python tool | qwen3-4b | 99% | 7.06 | 21% | 13% | 22% | 12% |
| Documentation questions | Python tool | trained | 99% | 13.1 | 36% | 9% | 4% | 28% |
| Documentation questions | Python tool + reference (elements used) | qwen3-4b | 100% | 4.08 | 10% | 4% | 5% | 7% |
| Documentation questions | Python tool + reference (elements used) | trained | 99% | 5.9 | 12% | 2% | 0% | 12% |
| Documentation questions | Python tool + reference (search) | qwen3-4b | 100% | 4.57 | 13% | 4% | 6% | 7% |
| Documentation questions | Python tool + reference (search) | trained | 99% | 5.48 | 13% | 0% | 2% | 11% |
| Aimed questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Aimed questions | no tool | trained | 0% | 0 | 0% | 0% | 6% | 0% |
| Aimed questions | Python tool | qwen3-4b | 98% | 5.02 | 17% | 4% | 32% | 6% |
| Aimed questions | Python tool | trained | 98% | 10.96 | 25% | 1% | 9% | 24% |
| Aimed questions | Python tool + reference (elements used) | qwen3-4b | 100% | 3.9 | 7% | 2% | 3% | 5% |
| Aimed questions | Python tool + reference (elements used) | trained | 100% | 5.96 | 12% | 0% | 0% | 12% |
| Aimed questions | Python tool + reference (search) | qwen3-4b | 100% | 5.14 | 14% | 6% | 13% | 9% |
| Aimed questions | Python tool + reference (search) | trained | 100% | 7.2 | 15% | 1% | 0% | 16% |
