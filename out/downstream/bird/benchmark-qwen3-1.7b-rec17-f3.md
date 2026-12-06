# BIRD dev with the SQL tool: `qwen3-1.7b-rec17-f3`

11 of 11 databases run, 1318 questions, one run. Right: 103 (8%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 103, answered with an error: 8, no answer (step limit or full context): 593, another wrong answer: 614; 22.1 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 1 (1%) | 55 | 2391 |
| `card_games` | 141 | 14 (10%) | 57 | 2158 |
| `codebase_community` | 164 | 19 (12%) | 54 | 3074 |
| `debit_card_specializing` | 62 | 1 (2%) | 28 | 1467 |
| `european_football_2` | 113 | 8 (7%) | 70 | 2956 |
| `financial` | 85 | 2 (2%) | 45 | 2175 |
| `formula_1` | 161 | 11 (7%) | 69 | 3389 |
| `student_club` | 148 | 13 (9%) | 38 | 2377 |
| `superhero` | 115 | 14 (12%) | 55 | 2811 |
| `thrombosis_prediction` | 131 | 4 (3%) | 59 | 3208 |
| `toxicology` | 121 | 16 (13%) | 63 | 3065 |
