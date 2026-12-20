# Tools against no tools, on each library's own documentation questions (bench2)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `mistral-small-24b`. 7 repositories with every condition, 120 questions, 3 runs each. Right answers: no tools 71.7 (60%) (72, 72, 71); generated tools 62.7 (52%) (66, 60, 62); one python tool 81.3 (68%) (82, 81, 81); python tool + reference (elements used) 105.7 (88%) (107, 103, 107); python tool + reference (search) 101.0 (84%) (103, 100, 100).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | Generated tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 11 | 1 of 1 | 6.3 (6, 7, 6) | 6.0 (7, 5, 6) | 9.0 (9, 9, 9) | 8.3 (10, 8, 7) | 7.0 (8, 7, 6) |
| `mcp` | 15 | 0 of 54 | none | none | none | none | none |
| `more_itertools` | 19 | 25 of 59 | 11.0 (11, 11, 11) | 9.7 (10, 9, 10) | 12.7 (13, 12, 13) | 17.3 (18, 16, 18) | 15.3 (16, 15, 15) |
| `networkx` | 20 | 3 of 45 | 7.0 (7, 7, 7) | 5.7 (6, 6, 5) | 11.3 (12, 11, 11) | 17.0 (17, 16, 18) | 17.7 (18, 17, 18) |
| `jinja2` | 9 | 11 of 58 | 6.0 (6, 6, 6) | 4.0 (4, 4, 4) | 4.0 (3, 4, 5) | 9.0 (9, 9, 9) | 9.0 (9, 9, 9) |
| `werkzeug` | 16 | 26 of 60 | 13.0 (13, 13, 13) | 11.0 (11, 11, 11) | 14.7 (15, 15, 14) | 13.7 (14, 14, 13) | 13.3 (13, 14, 13) |
| `packaging` | 28 | 41 of 60 | 20.0 (20, 20, 20) | 18.3 (20, 17, 18) | 15.7 (16, 16, 15) | 25.7 (25, 25, 27) | 23.7 (24, 23, 24) |
| `rsa` | 17 | 11 of 24 | 8.3 (9, 8, 8) | 8.0 (8, 8, 8) | 14.0 (14, 14, 14) | 14.7 (14, 15, 15) | 15.0 (15, 15, 15) |
| **7 repositories with every condition** | **120** | | **71.7 (60%) (72, 72, 71)** | **62.7 (52%) (66, 60, 62)** | **81.3 (68%) (82, 81, 81)** | **105.7 (88%) (107, 103, 107)** | **101.0 (84%) (103, 100, 100)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | generated tools | 2.0 of 11 | 2.0 | 2.0 | 0.0 | 0.0 |
| `dateutil` | one python tool | 11.0 of 11 | 9.0 | 16.0 | 5.0 | 0.0 |
| `dateutil` | python tool + reference (elements used) | 11.0 of 11 | 8.3 | 15.7 | 4.0 | 0.0 |
| `dateutil` | python tool + reference (search) | 11.0 of 11 | 7.0 | 121.3 | 113.0 | 0.0 |
| `more_itertools` | generated tools | 7.3 of 19 | 4.0 | 26.3 | 15.0 | 0.0 |
| `more_itertools` | one python tool | 19.0 of 19 | 12.7 | 37.7 | 6.3 | 0.0 |
| `more_itertools` | python tool + reference (elements used) | 18.0 of 19 | 17.3 | 18.0 | 0.0 | 0.0 |
| `more_itertools` | python tool + reference (search) | 19.0 of 19 | 15.3 | 22.0 | 4.0 | 0.0 |
| `networkx` | generated tools | 2.3 of 20 | 0.0 | 44.0 | 36.3 | 0.0 |
| `networkx` | one python tool | 20.0 of 20 | 11.3 | 76.0 | 57.7 | 0.0 |
| `networkx` | python tool + reference (elements used) | 19.3 of 20 | 17.0 | 21.7 | 2.3 | 0.0 |
| `networkx` | python tool + reference (search) | 20.0 of 20 | 17.7 | 38.3 | 18.7 | 0.0 |
| `jinja2` | generated tools | 4.0 of 9 | 3.0 | 8.3 | 0.0 | 0.0 |
| `jinja2` | one python tool | 9.0 of 9 | 4.0 | 55.7 | 47.3 | 0.0 |
| `jinja2` | python tool + reference (elements used) | 8.0 of 9 | 8.0 | 8.0 | 0.0 | 0.0 |
| `jinja2` | python tool + reference (search) | 9.0 of 9 | 9.0 | 9.0 | 0.0 | 0.0 |
| `werkzeug` | generated tools | 3.0 of 16 | 2.0 | 5.0 | 0.3 | 0.0 |
| `werkzeug` | one python tool | 16.0 of 16 | 14.7 | 22.7 | 6.7 | 0.0 |
| `werkzeug` | python tool + reference (elements used) | 15.0 of 16 | 13.7 | 16.0 | 1.0 | 0.0 |
| `werkzeug` | python tool + reference (search) | 15.0 of 16 | 12.3 | 25.3 | 11.3 | 0.0 |
| `packaging` | generated tools | 13.0 of 28 | 8.7 | 26.0 | 7.7 | 0.0 |
| `packaging` | one python tool | 28.0 of 28 | 15.7 | 125.0 | 100.7 | 0.0 |
| `packaging` | python tool + reference (elements used) | 28.0 of 28 | 25.7 | 55.7 | 28.0 | 0.0 |
| `packaging` | python tool + reference (search) | 26.0 of 28 | 23.7 | 82.3 | 57.7 | 0.0 |
| `rsa` | generated tools | 6.7 of 17 | 4.0 | 6.7 | 0.0 | 0.0 |
| `rsa` | one python tool | 17.0 of 17 | 14.0 | 26.0 | 9.0 | 0.0 |
| `rsa` | python tool + reference (elements used) | 15.0 of 17 | 13.7 | 15.3 | 0.3 | 0.0 |
| `rsa` | python tool + reference (search) | 15.0 of 17 | 14.0 | 15.0 | 0.0 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | Generated tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| true or false | 44 | 33 (75%) | 32 (73%) | 28 (64%) | 42 (95%) | 40 (91%) |
| another value | 76 | 39 (51%) | 34 (45%) | 54 (71%) | 65 (86%) | 63 (83%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | generated tools | 18 | 12 | 0.36 |
| no tools | one python tool | 14 | 24 | 0.14 |
| no tools | python tool + reference (elements used) | 5 | 40 | 7.9e-08 |
| no tools | python tool + reference (search) | 7 | 38 | 3.1e-06 |
| generated tools | one python tool | 8 | 24 | 0.007 |
| generated tools | python tool + reference (elements used) | 2 | 43 | 5.9e-11 |
| generated tools | python tool + reference (search) | 5 | 42 | 2.5e-08 |
| one python tool | python tool + reference (elements used) | 4 | 29 | 1.1e-05 |
| one python tool | python tool + reference (search) | 6 | 27 | 0.00032 |
| python tool + reference (elements used) | python tool + reference (search) | 8 | 4 | 0.39 |
