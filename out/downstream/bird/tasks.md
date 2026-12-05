# BIRD's dev questions, with answers from the gold query

1318 of 1534 questions kept, on 11 databases. A question is kept when its gold query, run twice in the sandbox, finishes within 5 seconds and gives the same plain rows, at most 20 of them. The question includes BIRD's hint. A model answers with a value; it is right when the value gives the same rows as the gold query (in order if the query orders them at the top level, columns in any order). This is close to BIRD's execution accuracy, not its official metric.

| Not kept | Questions |
| --- | --- |
| the result is too long for the worker | 127 |
| more than 20 rows | 87 |
| the gold query takes longer than 5 seconds | 2 |

| Rows in the answer | Questions |
| --- | --- |
| 1 | 1042 |
| 2 to 5 | 163 |
| 6 to 20 | 113 |

| BIRD's difficulty | Kept |
| --- | --- |
| simple | 786 |
| moderate | 405 |
| challenging | 127 |

| Database | Questions | Kept | Ordered |
| --- | --- | --- | --- |
| `california_schools` | 89 | 77 | 32 |
| `card_games` | 191 | 141 | 19 |
| `codebase_community` | 186 | 164 | 24 |
| `debit_card_specializing` | 64 | 62 | 20 |
| `european_football_2` | 129 | 113 | 34 |
| `financial` | 106 | 85 | 19 |
| `formula_1` | 174 | 161 | 58 |
| `student_club` | 158 | 148 | 18 |
| `superhero` | 129 | 115 | 14 |
| `thrombosis_prediction` | 163 | 131 | 27 |
| `toxicology` | 145 | 121 | 5 |

BIRD is under CC BY-SA 4.0 (https://bird-bench.github.io/), and so are the files in this folder.
