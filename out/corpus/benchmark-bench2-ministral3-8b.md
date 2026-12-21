# Tools against no tools, on each library's own documentation questions (bench2)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `ministral3-8b`. 7 repositories with every condition, 120 questions, 3 runs each. Right answers: no tools 63.0 (52%) (63, 63, 63); generated tools 58.7 (49%) (58, 58, 60); one python tool 90.7 (76%) (90, 93, 89); python tool + reference (elements used) 102.7 (86%) (102, 104, 102); python tool + reference (search) 95.3 (79%) (94, 95, 97).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | Generated tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 11 | 1 of 1 | 4.0 (4, 4, 4) | 5.0 (4, 5, 6) | 8.0 (8, 9, 7) | 7.7 (8, 8, 7) | 7.7 (7, 7, 9) |
| `mcp` | 15 | 0 of 54 | none | none | none | none | none |
| `more_itertools` | 19 | 25 of 59 | 9.0 (9, 9, 9) | 10.0 (10, 10, 10) | 12.0 (12, 12, 12) | 16.7 (17, 16, 17) | 15.0 (15, 15, 15) |
| `networkx` | 20 | 3 of 45 | 9.0 (9, 9, 9) | 2.3 (3, 2, 2) | 13.7 (14, 13, 14) | 16.3 (16, 17, 16) | 13.3 (13, 13, 14) |
| `jinja2` | 9 | 11 of 58 | 8.0 (8, 8, 8) | 6.7 (7, 7, 6) | 8.7 (9, 8, 9) | 9.0 (9, 9, 9) | 9.0 (9, 9, 9) |
| `werkzeug` | 16 | 26 of 60 | 12.0 (12, 12, 12) | 7.0 (7, 7, 7) | 13.3 (13, 15, 12) | 14.0 (14, 14, 14) | 13.7 (13, 14, 14) |
| `packaging` | 28 | 41 of 60 | 14.0 (14, 14, 14) | 17.0 (17, 17, 17) | 21.0 (20, 22, 21) | 24.0 (24, 24, 24) | 24.0 (24, 24, 24) |
| `rsa` | 17 | 11 of 24 | 7.0 (7, 7, 7) | 10.7 (10, 10, 12) | 14.0 (14, 14, 14) | 15.0 (14, 16, 15) | 12.7 (13, 13, 12) |
| **7 repositories with every condition** | **120** | | **63.0 (52%) (63, 63, 63)** | **58.7 (49%) (58, 58, 60)** | **90.7 (76%) (90, 93, 89)** | **102.7 (86%) (102, 104, 102)** | **95.3 (79%) (94, 95, 97)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | generated tools | 11.0 of 11 | 5.0 | 86.7 | 3.0 | 0.0 |
| `dateutil` | one python tool | 10.0 of 11 | 8.0 | 25.0 | 6.0 | 0.0 |
| `dateutil` | python tool + reference (elements used) | 9.7 of 11 | 7.7 | 52.0 | 32.3 | 0.0 |
| `dateutil` | python tool + reference (search) | 11.0 of 11 | 7.7 | 44.7 | 23.3 | 0.0 |
| `more_itertools` | generated tools | 13.7 of 19 | 8.0 | 315.7 | 58.0 | 0.0 |
| `more_itertools` | one python tool | 19.0 of 19 | 12.0 | 110.3 | 70.3 | 0.0 |
| `more_itertools` | python tool + reference (elements used) | 19.0 of 19 | 16.7 | 44.0 | 4.3 | 0.0 |
| `more_itertools` | python tool + reference (search) | 19.0 of 19 | 15.0 | 61.7 | 7.7 | 0.0 |
| `networkx` | generated tools | 8.7 of 20 | 1.3 | 367.7 | 74.7 | 0.0 |
| `networkx` | one python tool | 20.0 of 20 | 13.7 | 70.0 | 34.0 | 0.0 |
| `networkx` | python tool + reference (elements used) | 19.7 of 20 | 16.3 | 59.7 | 24.0 | 0.0 |
| `networkx` | python tool + reference (search) | 20.0 of 20 | 13.3 | 97.0 | 41.7 | 0.0 |
| `jinja2` | generated tools | 9.0 of 9 | 6.7 | 32.3 | 4.3 | 0.0 |
| `jinja2` | one python tool | 9.0 of 9 | 8.7 | 21.0 | 10.0 | 0.0 |
| `jinja2` | python tool + reference (elements used) | 9.0 of 9 | 9.0 | 9.0 | 0.0 | 0.0 |
| `jinja2` | python tool + reference (search) | 9.0 of 9 | 9.0 | 9.0 | 0.0 | 0.0 |
| `werkzeug` | generated tools | 9.7 of 16 | 7.0 | 226.0 | 7.0 | 0.0 |
| `werkzeug` | one python tool | 16.0 of 16 | 13.3 | 73.0 | 57.0 | 0.0 |
| `werkzeug` | python tool + reference (elements used) | 16.0 of 16 | 14.0 | 43.0 | 27.0 | 0.0 |
| `werkzeug` | python tool + reference (search) | 16.0 of 16 | 13.7 | 36.0 | 15.7 | 0.0 |
| `packaging` | generated tools | 23.0 of 28 | 16.7 | 343.3 | 110.3 | 0.0 |
| `packaging` | one python tool | 28.0 of 28 | 21.0 | 119.0 | 53.7 | 0.0 |
| `packaging` | python tool + reference (elements used) | 28.0 of 28 | 24.0 | 33.3 | 5.3 | 0.0 |
| `packaging` | python tool + reference (search) | 28.0 of 28 | 24.0 | 65.3 | 10.7 | 0.0 |
| `rsa` | generated tools | 13.3 of 17 | 7.7 | 314.3 | 8.7 | 0.0 |
| `rsa` | one python tool | 17.0 of 17 | 14.0 | 26.7 | 6.3 | 0.0 |
| `rsa` | python tool + reference (elements used) | 17.0 of 17 | 15.0 | 19.7 | 1.7 | 0.0 |
| `rsa` | python tool + reference (search) | 17.0 of 17 | 12.7 | 37.0 | 20.3 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | Generated tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| true or false | 44 | 30 (68%) | 26 (59%) | 38 (86%) | 40 (91%) | 41 (93%) |
| another value | 76 | 33 (43%) | 32 (42%) | 52 (68%) | 62 (82%) | 53 (70%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | generated tools | 28 | 23 | 0.58 |
| no tools | one python tool | 7 | 34 | 2.5e-05 |
| no tools | python tool + reference (elements used) | 2 | 41 | 2.2e-10 |
| no tools | python tool + reference (search) | 4 | 35 | 3.4e-07 |
| generated tools | one python tool | 8 | 40 | 3.3e-06 |
| generated tools | python tool + reference (elements used) | 5 | 49 | 3.9e-10 |
| generated tools | python tool + reference (search) | 8 | 44 | 4e-07 |
| one python tool | python tool + reference (elements used) | 6 | 18 | 0.023 |
| one python tool | python tool + reference (search) | 11 | 15 | 0.56 |
| python tool + reference (elements used) | python tool + reference (search) | 11 | 3 | 0.057 |
