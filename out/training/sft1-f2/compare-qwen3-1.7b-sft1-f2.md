# Before and after training: `qwen3-1.7b-sft1-f2` against `qwen3-1.7b`

Training data `sft1-f2`: 801 examples from the passed runs of qwen3-32b, qwen3-8b on 6 sources. The test sources gave no example: more-itertools__more-itertools, networkx__networkx, pypa__packaging, sakila.

A cell is the number of right answers: the mean of the runs, then each run in brackets. *Only* counts the questions that one model got right and the other did not, on the first run; p is the exact sign test on that split.

| Question set | Condition | Questions | qwen3-1.7b | qwen3-1.7b-sft1-f2 | Only qwen3-1.7b | Only qwen3-1.7b-sft1-f2 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Documentation questions | no tool | 67 | 21.7 (32%) (21, 22, 22) | 27.0 (40%) (27, 27, 27) | 1 | 7 | 0.07 |
| Documentation questions | Python tool | 67 | 21.0 (31%) (20, 21, 22) | 27.3 (41%) (28, 28, 26) | 6 | 14 | 0.12 |
| Documentation questions | Python tool + reference (elements used) | 67 | 19.3 (29%) (19, 20, 19) | 40.7 (61%) (41, 42, 39) | 5 | 27 | 0.00011 |
| Documentation questions | Python tool + reference (search) | 67 | 23.3 (35%) (25, 21, 24) | 38.0 (57%) (37, 37, 40) | 5 | 17 | 0.017 |
| Aimed questions | no tool | 29 | 3.0 (10%) (3, 3, 3) | 3.0 (10%) (3, 3, 3) | 1 | 1 | 1 |
| Aimed questions | Python tool | 29 | 9.3 (32%) (9, 9, 10) | 9.7 (33%) (10, 9, 10) | 4 | 5 | 1 |
| Aimed questions | Python tool + reference (elements used) | 29 | 13.0 (45%) (13, 13, 13) | 16.7 (57%) (16, 17, 17) | 4 | 7 | 0.55 |
| Aimed questions | Python tool + reference (search) | 29 | 10.7 (37%) (10, 11, 11) | 16.7 (57%) (17, 17, 16) | 3 | 10 | 0.092 |
| Database questions | no tool | 39 | 0.0 (0%) (0, 0, 0) | 0.0 (0%) (0, 0, 0) | 0 | 0 | 1 |
| Database questions | SQL tool | 39 | 17.0 (44%) (18, 14, 19) | 38.0 (97%) (38, 38, 38) | 0 | 20 | 1.9e-06 |

## How the student worked

Shares of all answers over the runs.

| Question set | Condition | Model | Called the tool | Calls per answer | The same call 3 times in a row | A call written as text | Needed the reminder | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Documentation questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 17% | 0% |
| Documentation questions | no tool | qwen3-1.7b-sft1-f2 | 0% | 0 | 0% | 0% | 4% | 0% |
| Documentation questions | Python tool | qwen3-1.7b | 100% | 9.2 | 54% | 37% | 49% | 13% |
| Documentation questions | Python tool | qwen3-1.7b-sft1-f2 | 99% | 5 | 63% | 2% | 1% | 0% |
| Documentation questions | Python tool + reference (elements used) | qwen3-1.7b | 97% | 11.04 | 39% | 26% | 43% | 20% |
| Documentation questions | Python tool + reference (elements used) | qwen3-1.7b-sft1-f2 | 98% | 4.31 | 38% | 2% | 4% | 0% |
| Documentation questions | Python tool + reference (search) | qwen3-1.7b | 96% | 8.8 | 32% | 24% | 48% | 15% |
| Documentation questions | Python tool + reference (search) | qwen3-1.7b-sft1-f2 | 98% | 3.43 | 30% | 2% | 6% | 0% |
| Aimed questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 14% | 0% |
| Aimed questions | no tool | qwen3-1.7b-sft1-f2 | 0% | 0 | 0% | 0% | 3% | 0% |
| Aimed questions | Python tool | qwen3-1.7b | 99% | 5.78 | 39% | 21% | 49% | 5% |
| Aimed questions | Python tool | qwen3-1.7b-sft1-f2 | 100% | 4.78 | 60% | 0% | 1% | 0% |
| Aimed questions | Python tool + reference (elements used) | qwen3-1.7b | 100% | 3.55 | 14% | 8% | 37% | 5% |
| Aimed questions | Python tool + reference (elements used) | qwen3-1.7b-sft1-f2 | 100% | 3.14 | 31% | 0% | 0% | 0% |
| Aimed questions | Python tool + reference (search) | qwen3-1.7b | 97% | 9.01 | 30% | 26% | 42% | 18% |
| Aimed questions | Python tool + reference (search) | qwen3-1.7b-sft1-f2 | 100% | 3.59 | 29% | 0% | 0% | 0% |
| Database questions | no tool | qwen3-1.7b | 0% | 0 | 0% | 0% | 20% | 0% |
| Database questions | no tool | qwen3-1.7b-sft1-f2 | 0% | 0 | 0% | 0% | 0% | 0% |
| Database questions | SQL tool | qwen3-1.7b | 99% | 1.16 | 2% | 2% | 60% | 1% |
| Database questions | SQL tool | qwen3-1.7b-sft1-f2 | 100% | 1.42 | 2% | 0% | 1% | 0% |
