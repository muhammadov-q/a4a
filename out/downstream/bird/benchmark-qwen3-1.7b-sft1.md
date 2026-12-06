# BIRD dev with the SQL tool: `qwen3-1.7b-sft1`

11 of 11 databases run, 1318 questions, one run. Right: 148 (11%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 148, answered with an error: 2, no answer (step limit or full context): 800, another wrong answer: 368; 18.5 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 1 (1%) | 63 | 2078 |
| `card_games` | 141 | 16 (11%) | 76 | 1876 |
| `codebase_community` | 164 | 29 (18%) | 94 | 3246 |
| `debit_card_specializing` | 62 | 1 (2%) | 32 | 1283 |
| `european_football_2` | 113 | 9 (8%) | 84 | 1289 |
| `financial` | 85 | 7 (8%) | 44 | 1030 |
| `formula_1` | 161 | 10 (6%) | 115 | 2791 |
| `student_club` | 148 | 38 (26%) | 62 | 2610 |
| `superhero` | 115 | 21 (18%) | 66 | 2815 |
| `thrombosis_prediction` | 131 | 6 (5%) | 93 | 2346 |
| `toxicology` | 121 | 10 (8%) | 71 | 2984 |
