# BIRD dev with the SQL tool: `qwen3-4b-rec4`

11 of 11 databases run, 1318 questions, one run. Right: 165 (13%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 165, answered with an error: 793, no answer (step limit or full context): 144, another wrong answer: 216; 13.0 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 1 (1%) | 23 | 1607 |
| `card_games` | 141 | 27 (19%) | 25 | 1675 |
| `codebase_community` | 164 | 44 (27%) | 13 | 1905 |
| `debit_card_specializing` | 62 | 6 (10%) | 6 | 683 |
| `european_football_2` | 113 | 15 (13%) | 12 | 1777 |
| `financial` | 85 | 2 (2%) | 0 | 759 |
| `formula_1` | 161 | 5 (3%) | 28 | 2597 |
| `student_club` | 148 | 18 (12%) | 8 | 1429 |
| `superhero` | 115 | 20 (17%) | 22 | 1721 |
| `thrombosis_prediction` | 131 | 14 (11%) | 7 | 1878 |
| `toxicology` | 121 | 13 (11%) | 0 | 1127 |
