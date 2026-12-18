# Before and after training: `qwen3-1.7b-sft2` against `qwen3-1.7b`

Training data `sft2`: 1094 examples from the passed runs of qwen3-32b, qwen3-8b on 7 sources. The test sources gave no example: chinook, dateutil__dateutil, pallets__werkzeug.

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-1.7b | qwen3-1.7b-sft2 | Only qwen3-1.7b | Only qwen3-1.7b-sft2 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 40 | 2.0 (5%) (2, 2, 2) | 0.0 (0%) (0, 0, 0) | 2 | 0 | 0.5 |
| Database questions | SQL tool | 40 | 18.0 (45%) (18, 18, 18) | 33.0 (82%) (33, 33, 33) | 4 | 19 | 0.0026 |
| Documentation questions | no tool | 27 | 4.0 (15%) (4, 4, 4) | 9.0 (33%) (9, 9, 9) | 0 | 5 | 0.062 |
| Documentation questions | Python tool | 27 | 8.0 (30%) (8, 9, 7) | 10.3 (38%) (10, 11, 10) | 3 | 5 | 0.73 |
| Aimed questions | no tool | 27 | 7.0 (26%) (7, 7, 7) | 10.0 (37%) (10, 10, 10) | 1 | 4 | 0.38 |
| Aimed questions | Python tool | 27 | 11.0 (41%) (11, 11, 11) | 11.0 (41%) (12, 10, 11) | 4 | 5 | 1 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 54% | 0% |
| Database questions | no tool | qwen3-1.7b-sft2 | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-1.7b | 100% | 3.09 | 8% | 4% | 56% | 3% |
| Database questions | SQL tool | qwen3-1.7b-sft2 | 100% | 7.84 | 15% | 0% | 0% | 18% |
| Documentation questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 7% | 0% |
| Documentation questions | no tool | qwen3-1.7b-sft2 | 0% | 0 | 0% | 0% | 4% | 0% |
| Documentation questions | Python tool | qwen3-1.7b | 95% | 8.93 | 57% | 24% | 44% | 15% |
| Documentation questions | Python tool | qwen3-1.7b-sft2 | 82% | 15.63 | 37% | 1% | 18% | 41% |
| Aimed questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 4% | 0% |
| Aimed questions | no tool | qwen3-1.7b-sft2 | 0% | 0 | 0% | 0% | 0% | 0% |
| Aimed questions | Python tool | qwen3-1.7b | 100% | 7.12 | 41% | 17% | 38% | 11% |
| Aimed questions | Python tool | qwen3-1.7b-sft2 | 100% | 20.88 | 51% | 21% | 1% | 49% |
