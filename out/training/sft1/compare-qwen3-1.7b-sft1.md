# Before and after training: `qwen3-1.7b-sft1` against `qwen3-1.7b`

Training data `sft1`: 997 examples from the passed runs of qwen3-32b, qwen3-8b on 7 sources. The test sources gave no example: chinook, dateutil__dateutil, pallets__werkzeug.

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-1.7b | qwen3-1.7b-sft1 | Only qwen3-1.7b | Only qwen3-1.7b-sft1 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 40 | 2.0 (5%) (2, 2, 2) | 1.0 (2%) (1, 1, 1) | 2 | 1 | 1 |
| Database questions | SQL tool | 40 | 18.0 (45%) (18, 18, 18) | 34.7 (87%) (35, 35, 34) | 2 | 19 | 0.00022 |
| Documentation questions | no tool | 27 | 4.0 (15%) (4, 4, 4) | 9.0 (33%) (9, 9, 9) | 0 | 5 | 0.062 |
| Documentation questions | Python tool | 27 | 8.0 (30%) (8, 9, 7) | 10.0 (37%) (10, 10, 10) | 2 | 4 | 0.69 |
| Documentation questions | Python tool + reference (elements used) | 27 | 7.3 (27%) (7, 7, 8) | 12.0 (44%) (12, 12, 12) | 3 | 8 | 0.23 |
| Documentation questions | Python tool + reference (search) | 27 | 3.0 (11%) (2, 4, 3) | 11.3 (42%) (11, 12, 11) | 0 | 9 | 0.0039 |
| Aimed questions | no tool | 27 | 7.0 (26%) (7, 7, 7) | 10.0 (37%) (10, 10, 10) | 1 | 4 | 0.38 |
| Aimed questions | Python tool | 27 | 11.0 (41%) (11, 11, 11) | 11.0 (41%) (11, 10, 12) | 5 | 5 | 1 |
| Aimed questions | Python tool + reference (elements used) | 27 | 14.7 (54%) (16, 14, 14) | 17.0 (63%) (17, 17, 17) | 5 | 6 | 1 |
| Aimed questions | Python tool + reference (search) | 27 | 8.3 (31%) (9, 9, 7) | 14.0 (52%) (13, 14, 15) | 3 | 7 | 0.34 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 54% | 0% |
| Database questions | no tool | qwen3-1.7b-sft1 | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-1.7b | 100% | 3.09 | 8% | 4% | 56% | 3% |
| Database questions | SQL tool | qwen3-1.7b-sft1 | 95% | 2.23 | 2% | 0% | 6% | 8% |
| Documentation questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 7% | 0% |
| Documentation questions | no tool | qwen3-1.7b-sft1 | 0% | 0 | 0% | 0% | 0% | 0% |
| Documentation questions | Python tool | qwen3-1.7b | 95% | 8.93 | 57% | 24% | 44% | 15% |
| Documentation questions | Python tool | qwen3-1.7b-sft1 | 91% | 18.75 | 51% | 0% | 17% | 44% |
| Documentation questions | Python tool + reference (elements used) | qwen3-1.7b | 93% | 9.38 | 32% | 32% | 48% | 21% |
| Documentation questions | Python tool + reference (elements used) | qwen3-1.7b-sft1 | 91% | 11.21 | 26% | 0% | 14% | 35% |
| Documentation questions | Python tool + reference (search) | qwen3-1.7b | 90% | 15.16 | 62% | 42% | 75% | 31% |
| Documentation questions | Python tool + reference (search) | qwen3-1.7b-sft1 | 91% | 15.33 | 38% | 0% | 11% | 37% |
| Aimed questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 4% | 0% |
| Aimed questions | no tool | qwen3-1.7b-sft1 | 0% | 0 | 0% | 0% | 4% | 0% |
| Aimed questions | Python tool | qwen3-1.7b | 100% | 7.12 | 41% | 17% | 38% | 11% |
| Aimed questions | Python tool | qwen3-1.7b-sft1 | 99% | 15.78 | 46% | 0% | 18% | 28% |
| Aimed questions | Python tool + reference (elements used) | qwen3-1.7b | 100% | 7.73 | 30% | 25% | 37% | 14% |
| Aimed questions | Python tool + reference (elements used) | qwen3-1.7b-sft1 | 100% | 13.54 | 37% | 0% | 7% | 30% |
| Aimed questions | Python tool + reference (search) | qwen3-1.7b | 100% | 15.11 | 53% | 42% | 54% | 30% |
| Aimed questions | Python tool + reference (search) | qwen3-1.7b-sft1 | 96% | 15.21 | 37% | 0% | 14% | 36% |
