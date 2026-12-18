# Before and after training: `qwen3-4b-sft1-f3` against `qwen3-4b`

Training data `sft1-f3`: 1122 examples from the passed runs of qwen3-32b, qwen3-8b on 7 sources. The test sources gave no example: northwind, pallets__jinja, sybrenstuvel__python-rsa.

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-4b | qwen3-4b-sft1-f3 | Only qwen3-4b | Only qwen3-4b-sft1-f3 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | 39 | 4.3 (11%) (4, 4, 5) | 5.0 (13%) (5, 5, 5) | 0 | 1 | 1 |
| Database questions | SQL tool | 39 | 34.3 (88%) (34, 34, 35) | 37.0 (95%) (37, 37, 37) | 0 | 3 | 0.25 |
| Documentation questions | no tool | 26 | 13.0 (50%) (13, 13, 13) | 11.0 (42%) (11, 11, 11) | 3 | 1 | 0.62 |
| Documentation questions | Python tool | 26 | 14.3 (55%) (14, 14, 15) | 15.7 (60%) (16, 16, 15) | 3 | 5 | 0.73 |
| Documentation questions | Python tool + reference (elements used) | 26 | 22.0 (85%) (22, 22, 22) | 24.0 (92%) (24, 24, 24) | 0 | 2 | 0.5 |
| Documentation questions | Python tool + reference (search) | 26 | 23.0 (88%) (23, 23, 23) | 23.0 (88%) (23, 23, 23) | 2 | 2 | 1 |
| Aimed questions | no tool | 6 | 2.0 (33%) (2, 2, 2) | 2.0 (33%) (2, 2, 2) | 0 | 0 | 1 |
| Aimed questions | Python tool | 6 | 1.0 (17%) (1, 1, 1) | 2.0 (33%) (2, 2, 2) | 0 | 1 | 1 |
| Aimed questions | Python tool + reference (elements used) | 6 | 4.0 (67%) (4, 4, 4) | 3.0 (50%) (3, 3, 3) | 2 | 1 | 1 |
| Aimed questions | Python tool + reference (search) | 6 | 2.0 (33%) (2, 2, 2) | 2.0 (33%) (2, 2, 2) | 0 | 0 | 1 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Database questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | no tool | qwen3-4b-sft1-f3 | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-4b | 100% | 1.03 | 0% | 0% | 3% | 0% |
| Database questions | SQL tool | qwen3-4b-sft1-f3 | 100% | 3 | 5% | 0% | 0% | 5% |
| Documentation questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Documentation questions | no tool | qwen3-4b-sft1-f3 | 0% | 0 | 0% | 0% | 0% | 0% |
| Documentation questions | Python tool | qwen3-4b | 100% | 6.95 | 18% | 12% | 19% | 13% |
| Documentation questions | Python tool | qwen3-4b-sft1-f3 | 97% | 11.01 | 30% | 0% | 10% | 24% |
| Documentation questions | Python tool + reference (elements used) | qwen3-4b | 100% | 2.5 | 4% | 0% | 6% | 4% |
| Documentation questions | Python tool + reference (elements used) | qwen3-4b-sft1-f3 | 100% | 4 | 5% | 0% | 0% | 8% |
| Documentation questions | Python tool + reference (search) | qwen3-4b | 100% | 2.56 | 4% | 0% | 0% | 4% |
| Documentation questions | Python tool + reference (search) | qwen3-4b-sft1-f3 | 100% | 2.54 | 4% | 0% | 0% | 4% |
| Aimed questions | no tool | qwen3-4b | 0% | 0 | 0% | 0% | 0% | 0% |
| Aimed questions | no tool | qwen3-4b-sft1-f3 | 0% | 0 | 0% | 0% | 17% | 0% |
| Aimed questions | Python tool | qwen3-4b | 100% | 13.33 | 50% | 22% | 28% | 22% |
| Aimed questions | Python tool | qwen3-4b-sft1-f3 | 100% | 20.83 | 50% | 0% | 0% | 50% |
| Aimed questions | Python tool + reference (elements used) | qwen3-4b | 100% | 8.72 | 33% | 0% | 28% | 6% |
| Aimed questions | Python tool + reference (elements used) | qwen3-4b-sft1-f3 | 100% | 20.5 | 50% | 0% | 0% | 50% |
| Aimed questions | Python tool + reference (search) | qwen3-4b | 100% | 16.06 | 44% | 39% | 28% | 33% |
| Aimed questions | Python tool + reference (search) | qwen3-4b-sft1-f3 | 100% | 27 | 61% | 0% | 0% | 67% |
