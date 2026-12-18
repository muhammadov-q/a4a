# Before and after training: `qwen3-1.7b-sft1-f3` against `qwen3-1.7b`

Training data `sft1-f3`: 1122 examples from the passed runs of qwen3-32b, qwen3-8b on 7 sources. The test sources gave no example: northwind, pallets__jinja, sybrenstuvel__python-rsa.

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-1.7b | qwen3-1.7b-sft1-f3 | Only qwen3-1.7b | Only qwen3-1.7b-sft1-f3 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 39 | 0.0 (0%) (0, 0, 0) | 0.0 (0%) (0, 0, 0) | 0 | 0 | 1 |
| Database questions | SQL tool | 39 | 17.0 (44%) (15, 18, 18) | 33.0 (85%) (33, 33, 33) | 0 | 18 | 7.6e-06 |
| Documentation questions | no tool | 26 | 7.0 (27%) (7, 7, 7) | 13.0 (50%) (13, 13, 13) | 1 | 7 | 0.07 |
| Documentation questions | Python tool | 26 | 12.7 (49%) (13, 13, 12) | 14.7 (56%) (15, 14, 15) | 3 | 5 | 0.73 |
| Documentation questions | Python tool + reference (elements used) | 26 | 12.3 (47%) (12, 13, 12) | 19.0 (73%) (19, 19, 19) | 1 | 8 | 0.039 |
| Documentation questions | Python tool + reference (search) | 26 | 11.7 (45%) (11, 12, 12) | 22.7 (87%) (23, 23, 22) | 0 | 12 | 0.00049 |
| Aimed questions | no tool | 6 | 1.0 (17%) (1, 1, 1) | 1.0 (17%) (1, 1, 1) | 1 | 1 | 1 |
| Aimed questions | Python tool | 6 | 1.0 (17%) (1, 1, 1) | 0.0 (0%) (0, 0, 0) | 1 | 0 | 1 |
| Aimed questions | Python tool + reference (elements used) | 6 | 2.0 (33%) (2, 2, 2) | 3.0 (50%) (3, 3, 3) | 0 | 1 | 1 |
| Aimed questions | Python tool + reference (search) | 6 | 1.3 (22%) (1, 2, 1) | 2.0 (33%) (2, 2, 2) | 1 | 2 | 1 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 13% | 0% |
| Database questions | no tool | qwen3-1.7b-sft1-f3 | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-1.7b | 100% | 3.32 | 6% | 5% | 58% | 5% |
| Database questions | SQL tool | qwen3-1.7b-sft1-f3 | 100% | 7 | 15% | 5% | 0% | 15% |
| Documentation questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 0% | 0% |
| Documentation questions | no tool | qwen3-1.7b-sft1-f3 | 0% | 0 | 0% | 0% | 12% | 0% |
| Documentation questions | Python tool | qwen3-1.7b | 96% | 4.4 | 35% | 22% | 49% | 3% |
| Documentation questions | Python tool | qwen3-1.7b-sft1-f3 | 96% | 13.82 | 54% | 3% | 22% | 22% |
| Documentation questions | Python tool + reference (elements used) | qwen3-1.7b | 96% | 3.15 | 19% | 8% | 38% | 4% |
| Documentation questions | Python tool + reference (elements used) | qwen3-1.7b-sft1-f3 | 96% | 8.06 | 23% | 0% | 5% | 17% |
| Documentation questions | Python tool + reference (search) | qwen3-1.7b | 96% | 4.74 | 22% | 13% | 36% | 5% |
| Documentation questions | Python tool + reference (search) | qwen3-1.7b-sft1-f3 | 96% | 3.15 | 5% | 0% | 4% | 5% |
| Aimed questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 0% | 0% |
| Aimed questions | no tool | qwen3-1.7b-sft1-f3 | 0% | 0 | 0% | 0% | 0% | 0% |
| Aimed questions | Python tool | qwen3-1.7b | 100% | 12.17 | 83% | 33% | 50% | 17% |
| Aimed questions | Python tool | qwen3-1.7b-sft1-f3 | 100% | 40 | 100% | 22% | 0% | 100% |
| Aimed questions | Python tool + reference (elements used) | qwen3-1.7b | 100% | 9.67 | 33% | 0% | 17% | 17% |
| Aimed questions | Python tool + reference (elements used) | qwen3-1.7b-sft1-f3 | 100% | 20.5 | 50% | 0% | 0% | 50% |
| Aimed questions | Python tool + reference (search) | qwen3-1.7b | 100% | 19.56 | 72% | 22% | 17% | 44% |
| Aimed questions | Python tool + reference (search) | qwen3-1.7b-sft1-f3 | 100% | 16.78 | 28% | 0% | 11% | 39% |
