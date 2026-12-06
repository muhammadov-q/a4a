# BIRD dev with the SQL tool: `qwen3-4b`

11 of 11 databases run, 1318 questions, one run. Right: 134 (10%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 134, answered with an error: 545, no answer (step limit or full context): 244, another wrong answer: 395; 9.8 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 2 (3%) | 29 | 1178 |
| `card_games` | 141 | 27 (19%) | 15 | 941 |
| `codebase_community` | 164 | 46 (28%) | 23 | 1348 |
| `debit_card_specializing` | 62 | 2 (3%) | 3 | 314 |
| `european_football_2` | 113 | 9 (8%) | 31 | 1525 |
| `financial` | 85 | 1 (1%) | 16 | 878 |
| `formula_1` | 161 | 10 (6%) | 47 | 2344 |
| `student_club` | 148 | 7 (5%) | 12 | 824 |
| `superhero` | 115 | 24 (21%) | 26 | 1288 |
| `thrombosis_prediction` | 131 | 4 (3%) | 26 | 1397 |
| `toxicology` | 121 | 2 (2%) | 16 | 923 |
