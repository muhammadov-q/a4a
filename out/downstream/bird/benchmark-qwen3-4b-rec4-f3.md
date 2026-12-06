# BIRD dev with the SQL tool: `qwen3-4b-rec4-f3`

11 of 11 databases run, 1318 questions, one run. Right: 182 (14%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 182, answered with an error: 279, no answer (step limit or full context): 546, another wrong answer: 311; 20.9 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 2 (3%) | 55 | 2346 |
| `card_games` | 141 | 25 (18%) | 53 | 2508 |
| `codebase_community` | 164 | 45 (27%) | 64 | 3057 |
| `debit_card_specializing` | 62 | 5 (8%) | 19 | 1029 |
| `european_football_2` | 113 | 21 (19%) | 44 | 2180 |
| `financial` | 85 | 2 (2%) | 28 | 1793 |
| `formula_1` | 161 | 7 (4%) | 96 | 4348 |
| `student_club` | 148 | 25 (17%) | 40 | 2257 |
| `superhero` | 115 | 19 (17%) | 61 | 2758 |
| `thrombosis_prediction` | 131 | 14 (11%) | 55 | 3165 |
| `toxicology` | 121 | 17 (14%) | 31 | 2153 |
