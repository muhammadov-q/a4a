# Public benchmarks: does training on the verified tasks help or hurt elsewhere?

Spider dev and BIRD dev (questions on SQLite databases, with the SQL tool; `out/downstream/spider/tasks.md`, `out/downstream/bird/tasks.md`), HumanEval and MBPP (plain Python, no tools, pass@1; MBPP's 500 test problems, two of which compare floats exactly and fail even with MBPP's own solution). One run each, temperature 0, thinking off. A trained student is compared with its untrained base on the same questions: "only base / only trained" counts the questions only one of the two gets right, with the exact sign test.

| Model | Spider dev | Only base / only trained | BIRD dev | Only base / only trained | HumanEval | Only base / only trained | MBPP | Only base / only trained |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `qwen3-1.7b` | 128 of 964 (13%) |  | 77 of 1318 (6%) |  | 114 of 164 (70%) |  | 237 of 500 (47%) |  |
| `qwen3-1.7b-rec17` | 214 of 964 (22%) | 56 / 142, p = 8.4e-10 | 119 of 1318 (9%) | 33 / 75, p = 6.6e-05 | 107 of 164 (65%) | 14 / 7, p = 0.19 | 251 of 500 (50%) | 31 / 45, p = 0.14 |
| `qwen3-1.7b-rec17-f2` | 332 of 964 (34%) | 40 / 244, p = 7.1e-37 | 155 of 1318 (12%) | 30 / 108, p = 1.6e-11 | 104 of 164 (63%) | 18 / 8, p = 0.076 | 250 of 500 (50%) | 29 / 42, p = 0.15 |
| `qwen3-1.7b-rec17-f3` | 184 of 964 (19%) | 67 / 123, p = 5.9e-05 | 103 of 1318 (8%) | 42 / 68, p = 0.017 | 104 of 164 (63%) | 18 / 8, p = 0.076 | 238 of 500 (48%) | 38 / 39, p = 1 |
| `qwen3-1.7b-sft1` | 278 of 964 (29%) | 44 / 194, p = 1.2e-23 | 148 of 1318 (11%) | 30 / 101, p = 3.5e-10 | 109 of 164 (66%) | 16 / 11, p = 0.44 | 244 of 500 (49%) | 33 / 40, p = 0.48 |
| `qwen3-1.7b-sft1-f2` | 203 of 964 (21%) | 56 / 131, p = 4.2e-08 | 106 of 1318 (8%) | 35 / 64, p = 0.0046 | 99 of 164 (60%) | 24 / 9, p = 0.014 | 235 of 500 (47%) | 28 / 26, p = 0.89 |
| `qwen3-1.7b-sft1-f3` | 223 of 964 (23%) | 52 / 147, p = 1.1e-11 | 110 of 1318 (8%) | 38 / 71, p = 0.002 | 105 of 164 (64%) | 17 / 8, p = 0.11 | 236 of 500 (47%) | 38 / 37, p = 1 |
| `qwen3-4b` | 162 of 964 (17%) |  | 134 of 1318 (10%) |  | 129 of 164 (79%) |  | 326 of 500 (65%) |  |
| `qwen3-4b-rec4` | 189 of 964 (20%) | 52 / 79, p = 0.023 | 165 of 1318 (13%) | 39 / 70, p = 0.0039 | 125 of 164 (76%) | 11 / 7, p = 0.48 | 317 of 500 (63%) | 25 / 16, p = 0.21 |
| `qwen3-4b-rec4-f2` | 236 of 964 (24%) | 48 / 122, p = 1.3e-08 | 168 of 1318 (13%) | 38 / 72, p = 0.0015 | 133 of 164 (81%) | 6 / 10, p = 0.45 | 325 of 500 (65%) | 23 / 22, p = 1 |
| `qwen3-4b-rec4-f3` | 252 of 964 (26%) | 45 / 135, p = 1.2e-11 | 182 of 1318 (14%) | 37 / 85, p = 1.6e-05 | 129 of 164 (79%) | 8 / 8, p = 1 | 323 of 500 (65%) | 20 / 17, p = 0.74 |
| `qwen3-4b-sft1` | 217 of 964 (23%) | 55 / 110, p = 2.2e-05 | 203 of 1318 (15%) | 41 / 110, p = 1.8e-08 | 124 of 164 (76%) | 10 / 5, p = 0.3 | 320 of 500 (64%) | 22 / 16, p = 0.42 |
| `qwen3-4b-sft1-f2` | 366 of 964 (38%) | 40 / 244, p = 7.1e-37 | 219 of 1318 (17%) | 40 / 125, p = 2.2e-11 | 125 of 164 (76%) | 13 / 9, p = 0.52 | 320 of 500 (64%) | 30 / 24, p = 0.5 |
| `qwen3-4b-sft1-f3` | 241 of 964 (25%) | 49 / 128, p = 2.5e-09 | 166 of 1318 (13%) | 33 / 65, p = 0.0016 | 129 of 164 (79%) | 7 / 7, p = 1 | 320 of 500 (64%) | 23 / 17, p = 0.43 |
| `qwen3-8b` | 413 of 964 (43%) |  | 310 of 1318 (24%) |  | 138 of 164 (84%) |  | 345 of 500 (69%) |  |

Mean over the folds (each fold's student saw different training sources and none of these benchmarks):

| Base | Recipe | Folds | Spider dev | BIRD dev | HumanEval | MBPP |
| --- | --- | --- | --- | --- | --- | --- |
| `qwen3-1.7b` | rec17 | 3 | 25% (19% to 34%) | 10% (8% to 12%) | 64% (63% to 65%) | 49% (48% to 50%) |
| `qwen3-1.7b` | sft1 | 3 | 24% (21% to 29%) | 9% (8% to 11%) | 64% (60% to 66%) | 48% (47% to 49%) |
| `qwen3-4b` | rec4 | 3 | 23% (20% to 26%) | 13% (13% to 14%) | 79% (76% to 81%) | 64% (63% to 65%) |
| `qwen3-4b` | sft1 | 3 | 28% (23% to 38%) | 15% (13% to 17%) | 77% (76% to 79%) | 64% (64% to 64%) |

What became of the Spider dev questions:

| Model | Right | Answered with an error | No answer (step limit or full context) | Another wrong answer | Tool calls per question |
| --- | --- | --- | --- | --- | --- |
| `qwen3-1.7b-rec17-f2` | 332 | 0 | 302 | 330 | 14.5 |
| `qwen3-1.7b-rec17-f3` | 184 | 9 | 263 | 508 | 16.9 |
| `qwen3-1.7b-rec17` | 214 | 3 | 502 | 245 | 21.7 |
| `qwen3-1.7b-sft1-f2` | 203 | 18 | 185 | 558 | 13.0 |
| `qwen3-1.7b-sft1-f3` | 223 | 1 | 526 | 214 | 22.6 |
| `qwen3-1.7b-sft1` | 278 | 5 | 460 | 221 | 20.1 |
| `qwen3-1.7b` | 128 | 120 | 36 | 680 | 3.3 |
| `qwen3-4b-rec4-f2` | 236 | 497 | 103 | 128 | 8.5 |
| `qwen3-4b-rec4-f3` | 252 | 160 | 372 | 180 | 18.5 |
| `qwen3-4b-rec4` | 189 | 492 | 177 | 106 | 12.4 |
| `qwen3-4b-sft1-f2` | 366 | 99 | 241 | 258 | 13.1 |
| `qwen3-4b-sft1-f3` | 241 | 5 | 610 | 108 | 26.1 |
| `qwen3-4b-sft1` | 217 | 169 | 426 | 152 | 20.1 |
| `qwen3-4b` | 162 | 266 | 127 | 409 | 7.7 |
| `qwen3-8b` | 413 | 163 | 60 | 328 | 7.1 |

What became of the BIRD dev questions:

| Model | Right | Answered with an error | No answer (step limit or full context) | Another wrong answer | Tool calls per question |
| --- | --- | --- | --- | --- | --- |
| `qwen3-1.7b-rec17-f2` | 155 | 0 | 677 | 486 | 17.6 |
| `qwen3-1.7b-rec17-f3` | 103 | 8 | 593 | 614 | 22.1 |
| `qwen3-1.7b-rec17` | 119 | 4 | 803 | 392 | 21.8 |
| `qwen3-1.7b-sft1-f2` | 106 | 60 | 278 | 874 | 14.2 |
| `qwen3-1.7b-sft1-f3` | 110 | 0 | 857 | 351 | 23.8 |
| `qwen3-1.7b-sft1` | 148 | 2 | 800 | 368 | 18.5 |
| `qwen3-1.7b` | 77 | 176 | 137 | 928 | 5.8 |
| `qwen3-4b-rec4-f2` | 168 | 786 | 146 | 218 | 10.1 |
| `qwen3-4b-rec4-f3` | 182 | 279 | 546 | 311 | 20.9 |
| `qwen3-4b-rec4` | 165 | 793 | 144 | 216 | 13.0 |
| `qwen3-4b-sft1-f2` | 219 | 177 | 576 | 346 | 18.3 |
| `qwen3-4b-sft1-f3` | 166 | 7 | 945 | 200 | 29.2 |
| `qwen3-4b-sft1` | 203 | 144 | 680 | 291 | 23.5 |
| `qwen3-4b` | 134 | 545 | 244 | 395 | 9.8 |
| `qwen3-8b` | 310 | 249 | 144 | 615 | 8.7 |
