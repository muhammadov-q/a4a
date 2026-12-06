# BIRD dev with the SQL tool: `qwen3-4b-sft1-f2`

11 of 11 databases run, 1318 questions, one run. Right: 219 (17%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 219, answered with an error: 177, no answer (step limit or full context): 576, another wrong answer: 346; 18.3 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 6 (8%) | 44 | 1045 |
| `card_games` | 141 | 29 (21%) | 52 | 2081 |
| `codebase_community` | 164 | 58 (35%) | 60 | 2275 |
| `debit_card_specializing` | 62 | 4 (6%) | 24 | 1076 |
| `european_football_2` | 113 | 16 (14%) | 70 | 2486 |
| `financial` | 85 | 3 (4%) | 47 | 2169 |
| `formula_1` | 161 | 13 (8%) | 92 | 3710 |
| `student_club` | 148 | 22 (15%) | 27 | 1841 |
| `superhero` | 115 | 42 (37%) | 38 | 1853 |
| `thrombosis_prediction` | 131 | 4 (3%) | 106 | 4320 |
| `toxicology` | 121 | 22 (18%) | 16 | 1320 |
