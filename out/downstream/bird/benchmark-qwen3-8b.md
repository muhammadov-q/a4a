# BIRD dev with the SQL tool: `qwen3-8b`

11 of 11 databases run, 1318 questions, one run. Right: 310 (24%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 310, answered with an error: 249, no answer (step limit or full context): 144, another wrong answer: 615; 8.7 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 4 (5%) | 14 | 861 |
| `card_games` | 141 | 32 (23%) | 13 | 1019 |
| `codebase_community` | 164 | 63 (38%) | 14 | 1187 |
| `debit_card_specializing` | 62 | 7 (11%) | 7 | 672 |
| `european_football_2` | 113 | 34 (30%) | 11 | 935 |
| `financial` | 85 | 18 (21%) | 6 | 755 |
| `formula_1` | 161 | 25 (16%) | 35 | 1973 |
| `student_club` | 148 | 34 (23%) | 6 | 874 |
| `superhero` | 115 | 34 (30%) | 18 | 1126 |
| `thrombosis_prediction` | 131 | 27 (21%) | 9 | 1096 |
| `toxicology` | 121 | 32 (26%) | 11 | 933 |
