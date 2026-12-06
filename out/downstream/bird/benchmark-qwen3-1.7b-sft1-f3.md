# BIRD dev with the SQL tool: `qwen3-1.7b-sft1-f3`

11 of 11 databases run, 1318 questions, one run. Right: 110 (8%). An answer is right when it gives the same rows as the gold query (out/downstream/bird/tasks.md). right: 110, answered with an error: 0, no answer (step limit or full context): 857, another wrong answer: 351; 23.8 tool calls per question.

| Database | Questions | Right | No answer | Tool calls |
| --- | --- | --- | --- | --- |
| `california_schools` | 77 | 0 (0%) | 60 | 2255 |
| `card_games` | 141 | 10 (7%) | 67 | 1961 |
| `codebase_community` | 164 | 27 (16%) | 84 | 3492 |
| `debit_card_specializing` | 62 | 3 (5%) | 43 | 1666 |
| `european_football_2` | 113 | 5 (4%) | 93 | 2668 |
| `financial` | 85 | 4 (5%) | 61 | 2130 |
| `formula_1` | 161 | 9 (6%) | 116 | 3475 |
| `student_club` | 148 | 18 (12%) | 79 | 3313 |
| `superhero` | 115 | 20 (17%) | 71 | 2920 |
| `thrombosis_prediction` | 131 | 2 (2%) | 101 | 4015 |
| `toxicology` | 121 | 12 (10%) | 82 | 3420 |
