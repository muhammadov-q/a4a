# BIRD dev with the SQL tool: `qwen3-4b-sft1`

11 of 11 databases run, 1318 questions, one run. Right: 203 (15%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 203, answered with an error: 144, no answer (step limit or full context): 680, another wrong answer: 291; 23.5 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 2 (3%) | 54 | 2216 |
| `card_games` | 141 | 23 (16%) | 63 | 2750 |
| `codebase_community` | 164 | 44 (27%) | 91 | 3856 |
| `debit_card_specializing` | 62 | 9 (15%) | 23 | 1208 |
| `european_football_2` | 113 | 15 (13%) | 77 | 3353 |
| `financial` | 85 | 10 (12%) | 22 | 1460 |
| `formula_1` | 161 | 13 (8%) | 110 | 4675 |
| `student_club` | 148 | 25 (17%) | 66 | 3065 |
| `superhero` | 115 | 22 (19%) | 68 | 2988 |
| `thrombosis_prediction` | 131 | 19 (15%) | 68 | 3314 |
| `toxicology` | 121 | 21 (17%) | 38 | 2146 |
