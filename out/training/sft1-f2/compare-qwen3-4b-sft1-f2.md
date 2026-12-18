# Before and after training: `qwen3-4b-sft1-f2` against `qwen3-4b`

Training data `sft1-f2`: 801 examples from the passed runs of qwen3-32b, qwen3-8b on 6 sources. The test sources gave no example: more-itertools__more-itertools, networkx__networkx, pypa__packaging, sakila.

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-4b | qwen3-4b-sft1-f2 | Only qwen3-4b | Only qwen3-4b-sft1-f2 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Documentation questions | no tool | 67 | 31.7 (47%) (32, 31, 32) | 28.7 (43%) (29, 29, 28) | 8 | 5 | 0.58 |
| Documentation questions | Python tool | 67 | 35.3 (53%) (36, 34, 36) | 31.7 (47%) (32, 32, 31) | 13 | 9 | 0.52 |
| Documentation questions | Python tool + reference (elements used) | 67 | 51.3 (77%) (51, 52, 51) | 50.3 (75%) (51, 50, 50) | 5 | 5 | 1 |
| Documentation questions | Python tool + reference (search) | 67 | 45.0 (67%) (45, 45, 45) | 51.3 (77%) (52, 52, 50) | 5 | 12 | 0.14 |
| Aimed questions | no tool | 29 | 10.0 (34%) (10, 10, 10) | 12.0 (41%) (12, 12, 12) | 2 | 4 | 0.69 |
| Aimed questions | Python tool | 29 | 17.0 (59%) (17, 17, 17) | 16.3 (56%) (16, 17, 16) | 2 | 1 | 1 |
| Aimed questions | Python tool + reference (elements used) | 29 | 23.3 (80%) (23, 23, 24) | 25.0 (86%) (25, 25, 25) | 0 | 2 | 0.5 |
| Aimed questions | Python tool + reference (search) | 29 | 22.3 (77%) (23, 22, 22) | 24.3 (84%) (24, 25, 24) | 2 | 3 | 1 |
| Database questions | no tool | 39 | 9.0 (23%) (9, 9, 9) | 12.0 (31%) (12, 12, 12) | 0 | 3 | 0.25 |
| Database questions | SQL tool | 39 | 32.0 (82%) (32, 32, 32) | 38.0 (97%) (38, 38, 38) | 0 | 6 | 0.031 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Documentation questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Documentation questions | no tool | qwen3-4b-sft1-f2 | 0% | 0 | 0% | 0% | 0% | 0% |
| Documentation questions | Python tool | qwen3-4b | 100% | 7.83 | 25% | 16% | 28% | 12% |
| Documentation questions | Python tool | qwen3-4b-sft1-f2 | 100% | 13.77 | 40% | 15% | 4% | 27% |
| Documentation questions | Python tool + reference (elements used) | qwen3-4b | 100% | 3.58 | 8% | 4% | 4% | 6% |
| Documentation questions | Python tool + reference (elements used) | qwen3-4b-sft1-f2 | 100% | 4.4 | 9% | 4% | 0% | 8% |
| Documentation questions | Python tool + reference (search) | qwen3-4b | 100% | 3.13 | 10% | 4% | 6% | 4% |
| Documentation questions | Python tool + reference (search) | qwen3-4b-sft1-f2 | 100% | 3.72 | 10% | 0% | 4% | 5% |
| Aimed questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Aimed questions | no tool | qwen3-4b-sft1-f2 | 0% | 0 | 0% | 0% | 10% | 0% |
| Aimed questions | Python tool | qwen3-4b | 99% | 2.09 | 7% | 0% | 36% | 0% |
| Aimed questions | Python tool | qwen3-4b-sft1-f2 | 97% | 6.75 | 17% | 2% | 17% | 12% |
| Aimed questions | Python tool + reference (elements used) | qwen3-4b | 100% | 2.59 | 3% | 3% | 0% | 3% |
| Aimed questions | Python tool + reference (elements used) | qwen3-4b-sft1-f2 | 100% | 2.55 | 3% | 0% | 0% | 3% |
| Aimed questions | Python tool + reference (search) | qwen3-4b | 100% | 1.51 | 1% | 0% | 13% | 0% |
| Aimed questions | Python tool + reference (search) | qwen3-4b-sft1-f2 | 100% | 3.3 | 6% | 2% | 0% | 6% |
| Database questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | no tool | qwen3-4b-sft1-f2 | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-4b | 100% | 1 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-4b-sft1-f2 | 100% | 2 | 3% | 0% | 0% | 3% |
