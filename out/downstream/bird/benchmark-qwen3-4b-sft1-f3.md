# BIRD dev with the SQL tool: `qwen3-4b-sft1-f3`

11 of 11 databases run, 1318 questions, one run. Right: 166 (13%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 166, answered with an error: 7, no answer (step limit or full context): 945, another wrong answer: 200; 29.2 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 1 (1%) | 69 | 2740 |
| `card_games` | 141 | 28 (20%) | 75 | 3087 |
| `codebase_community` | 164 | 47 (29%) | 96 | 3935 |
| `debit_card_specializing` | 62 | 5 (8%) | 40 | 1668 |
| `european_football_2` | 113 | 13 (12%) | 89 | 3277 |
| `financial` | 85 | 1 (1%) | 76 | 2992 |
| `formula_1` | 161 | 9 (6%) | 129 | 5321 |
| `student_club` | 148 | 22 (15%) | 94 | 3940 |
| `superhero` | 115 | 21 (18%) | 82 | 3348 |
| `thrombosis_prediction` | 131 | 9 (7%) | 106 | 4481 |
| `toxicology` | 121 | 10 (8%) | 89 | 3675 |
