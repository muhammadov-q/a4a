# BIRD dev with the SQL tool: `qwen3-1.7b-rec17`

11 of 11 databases run, 1318 questions, one run. Right: 119 (9%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 119, answered with an error: 4, no answer (step limit or full context): 803, another wrong answer: 392; 21.8 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 2 (3%) | 60 | 2242 |
| `card_games` | 141 | 15 (11%) | 70 | 1900 |
| `codebase_community` | 164 | 29 (18%) | 91 | 3506 |
| `debit_card_specializing` | 62 | 2 (3%) | 39 | 1515 |
| `european_football_2` | 113 | 6 (5%) | 98 | 2531 |
| `financial` | 85 | 3 (4%) | 53 | 2038 |
| `formula_1` | 161 | 10 (6%) | 102 | 3279 |
| `student_club` | 148 | 23 (16%) | 68 | 2838 |
| `superhero` | 115 | 18 (16%) | 64 | 2649 |
| `thrombosis_prediction` | 131 | 3 (2%) | 87 | 3222 |
| `toxicology` | 121 | 8 (7%) | 71 | 3015 |
