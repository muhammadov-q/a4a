# BIRD dev with the SQL tool: `qwen3-1.7b`

11 of 11 databases run, 1318 questions, one run. Right: 77 (6%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 77, answered with an error: 176, no answer (step limit or full context): 137, another wrong answer: 928; 5.8 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 2 (3%) | 19 | 892 |
| `card_games` | 141 | 11 (8%) | 6 | 401 |
| `codebase_community` | 164 | 26 (16%) | 14 | 853 |
| `debit_card_specializing` | 62 | 1 (2%) | 13 | 506 |
| `european_football_2` | 113 | 9 (8%) | 19 | 690 |
| `financial` | 85 | 3 (4%) | 9 | 542 |
| `formula_1` | 161 | 2 (1%) | 15 | 930 |
| `student_club` | 148 | 5 (3%) | 10 | 753 |
| `superhero` | 115 | 11 (10%) | 6 | 457 |
| `thrombosis_prediction` | 131 | 3 (2%) | 21 | 1231 |
| `toxicology` | 121 | 4 (3%) | 5 | 449 |
