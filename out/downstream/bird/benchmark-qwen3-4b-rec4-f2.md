# BIRD dev with the SQL tool: `qwen3-4b-rec4-f2`

11 of 11 databases run, 1318 questions, one run. Right: 168 (13%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 168, answered with an error: 786, no answer (step limit or full context): 146, another wrong answer: 218; 10.1 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 1 (1%) | 28 | 1663 |
| `card_games` | 141 | 26 (18%) | 14 | 1265 |
| `codebase_community` | 164 | 46 (28%) | 8 | 1187 |
| `debit_card_specializing` | 62 | 3 (5%) | 6 | 568 |
| `european_football_2` | 113 | 13 (12%) | 17 | 1185 |
| `financial` | 85 | 1 (1%) | 1 | 591 |
| `formula_1` | 161 | 8 (5%) | 37 | 2437 |
| `student_club` | 148 | 27 (18%) | 10 | 1153 |
| `superhero` | 115 | 19 (17%) | 19 | 1366 |
| `thrombosis_prediction` | 131 | 13 (10%) | 6 | 1291 |
| `toxicology` | 121 | 11 (9%) | 0 | 669 |
