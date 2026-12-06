# BIRD dev with the SQL tool: `qwen3-1.7b-rec17-f2`

11 of 11 databases run, 1318 questions, one run. Right: 155 (12%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 155, answered with an error: 0, no answer (step limit or full context): 677, another wrong answer: 486; 17.6 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 4 (5%) | 53 | 1788 |
| `card_games` | 141 | 22 (16%) | 68 | 1989 |
| `codebase_community` | 164 | 34 (21%) | 85 | 2091 |
| `debit_card_specializing` | 62 | 3 (5%) | 33 | 1374 |
| `european_football_2` | 113 | 15 (13%) | 74 | 1556 |
| `financial` | 85 | 3 (4%) | 43 | 1447 |
| `formula_1` | 161 | 9 (6%) | 98 | 2929 |
| `student_club` | 148 | 20 (14%) | 54 | 2496 |
| `superhero` | 115 | 22 (19%) | 53 | 2458 |
| `thrombosis_prediction` | 131 | 5 (4%) | 70 | 2957 |
| `toxicology` | 121 | 18 (15%) | 46 | 2166 |
