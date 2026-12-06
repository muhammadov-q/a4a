# BIRD dev with the SQL tool: `qwen3-1.7b-sft1-f2`

11 of 11 databases run, 1318 questions, one run. Right: 106 (8%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 106, answered with an error: 60, no answer (step limit or full context): 278, another wrong answer: 874; 14.2 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 4 (5%) | 21 | 1277 |
| `card_games` | 141 | 17 (12%) | 18 | 1365 |
| `codebase_community` | 164 | 24 (15%) | 26 | 2038 |
| `debit_card_specializing` | 62 | 1 (2%) | 23 | 1250 |
| `european_football_2` | 113 | 11 (10%) | 45 | 2160 |
| `financial` | 85 | 1 (1%) | 21 | 1505 |
| `formula_1` | 161 | 8 (5%) | 44 | 2647 |
| `student_club` | 148 | 8 (5%) | 22 | 1854 |
| `superhero` | 115 | 16 (14%) | 10 | 1040 |
| `thrombosis_prediction` | 131 | 2 (2%) | 31 | 2230 |
| `toxicology` | 121 | 14 (12%) | 17 | 1389 |
