# Before and after training: `qwen3-4b-sft1` against `qwen3-4b`

Training data `sft1`: 997 examples from the passed runs of qwen3-32b, qwen3-8b on 7 sources. The test sources gave no example: chinook, dateutil__dateutil, pallets__werkzeug.

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-4b | qwen3-4b-sft1 | Only qwen3-4b | Only qwen3-4b-sft1 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 40 | 3.0 (8%) (3, 3, 3) | 2.0 (5%) (2, 2, 2) | 1 | 0 | 1 |
| Database questions | SQL tool | 40 | 31.0 (78%) (31, 31, 31) | 39.0 (98%) (39, 39, 39) | 0 | 8 | 0.0078 |
| Documentation questions | no tool | 27 | 4.0 (15%) (4, 4, 4) | 10.0 (37%) (10, 10, 10) | 0 | 6 | 0.031 |
| Documentation questions | Python tool | 27 | 19.0 (70%) (19, 19, 19) | 16.0 (59%) (16, 16, 16) | 3 | 0 | 0.25 |
| Documentation questions | Python tool + reference (elements used) | 27 | 16.0 (59%) (16, 15, 17) | 16.3 (60%) (16, 17, 16) | 3 | 3 | 1 |
| Documentation questions | Python tool + reference (search) | 27 | 13.0 (48%) (13, 13, 13) | 15.7 (58%) (16, 16, 15) | 2 | 5 | 0.45 |
| Aimed questions | no tool | 27 | 11.0 (41%) (11, 11, 11) | 14.0 (52%) (14, 14, 14) | 0 | 3 | 0.25 |
| Aimed questions | Python tool | 27 | 13.7 (51%) (14, 13, 14) | 13.0 (48%) (14, 12, 13) | 3 | 3 | 1 |
| Aimed questions | Python tool + reference (elements used) | 27 | 23.7 (88%) (23, 24, 24) | 22.3 (83%) (23, 22, 22) | 0 | 0 | 1 |
| Aimed questions | Python tool + reference (search) | 27 | 17.7 (65%) (17, 19, 17) | 18.7 (69%) (18, 18, 20) | 1 | 2 | 1 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | no tool | qwen3-4b-sft1 | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-4b | 100% | 1.52 | 1% | 1% | 7% | 1% |
| Database questions | SQL tool | qwen3-4b-sft1 | 100% | 2.1 | 2% | 0% | 0% | 2% |
| Documentation questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Documentation questions | no tool | qwen3-4b-sft1 | 0% | 0 | 0% | 0% | 2% | 0% |
| Documentation questions | Python tool | qwen3-4b | 96% | 5.27 | 15% | 6% | 12% | 10% |
| Documentation questions | Python tool | qwen3-4b-sft1 | 96% | 13.44 | 31% | 0% | 0% | 35% |
| Documentation questions | Python tool + reference (elements used) | qwen3-4b | 99% | 6.84 | 22% | 7% | 7% | 14% |
| Documentation questions | Python tool + reference (elements used) | qwen3-4b-sft1 | 96% | 11.43 | 27% | 0% | 1% | 30% |
| Documentation questions | Python tool + reference (search) | qwen3-4b | 100% | 10.06 | 28% | 7% | 14% | 17% |
| Documentation questions | Python tool + reference (search) | qwen3-4b-sft1 | 98% | 12.69 | 30% | 0% | 0% | 32% |
| Aimed questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Aimed questions | no tool | qwen3-4b-sft1 | 0% | 0 | 0% | 0% | 0% | 0% |
| Aimed questions | Python tool | qwen3-4b | 96% | 6.32 | 21% | 5% | 30% | 10% |
| Aimed questions | Python tool | qwen3-4b-sft1 | 100% | 13.28 | 27% | 0% | 2% | 31% |
| Aimed questions | Python tool + reference (elements used) | qwen3-4b | 100% | 4.25 | 5% | 0% | 0% | 7% |
| Aimed questions | Python tool + reference (elements used) | qwen3-4b-sft1 | 100% | 6.4 | 14% | 0% | 0% | 14% |
| Aimed questions | Python tool + reference (search) | qwen3-4b | 100% | 6.62 | 22% | 5% | 11% | 12% |
| Aimed questions | Python tool + reference (search) | qwen3-4b-sft1 | 99% | 6.99 | 15% | 0% | 1% | 15% |
