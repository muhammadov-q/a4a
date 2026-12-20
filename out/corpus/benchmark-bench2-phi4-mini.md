# Tools against no tools, on each library's own documentation questions (bench2)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `phi4-mini`. 7 repositories with every condition, 120 questions, 3 runs each. Right answers: no tools 44.7 (37%) (45, 45, 44); one python tool 56.7 (47%) (58, 56, 56); python tool + reference (elements used) 63.7 (53%) (63, 62, 66); python tool + reference (search) 56.3 (47%) (55, 55, 59).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 11 | 1 of 1 | 2.0 (2, 2, 2) | 1.3 (2, 1, 1) | 2.0 (2, 2, 2) | 0.3 (0, 0, 1) |
| `mcp` | 15 | 0 of 54 | none | none | none | none |
| `more_itertools` | 19 | 25 of 59 | 5.0 (5, 5, 5) | 11.3 (12, 11, 11) | 13.7 (13, 14, 14) | 9.0 (9, 9, 9) |
| `networkx` | 20 | 3 of 45 | 1.0 (1, 1, 1) | 8.0 (8, 8, 8) | 6.0 (6, 6, 6) | 5.3 (5, 5, 6) |
| `jinja2` | 9 | 11 of 58 | 6.0 (6, 6, 6) | 6.0 (6, 6, 6) | 7.0 (7, 7, 7) | 8.0 (8, 8, 8) |
| `werkzeug` | 16 | 26 of 60 | 8.0 (8, 8, 8) | 11.0 (11, 11, 11) | 9.3 (9, 8, 11) | 9.7 (10, 9, 10) |
| `packaging` | 28 | 41 of 60 | 17.7 (18, 18, 17) | 17.0 (17, 17, 17) | 17.7 (18, 17, 18) | 15.3 (15, 15, 16) |
| `rsa` | 17 | 11 of 24 | 5.0 (5, 5, 5) | 2.0 (2, 2, 2) | 8.0 (8, 8, 8) | 8.7 (8, 9, 9) |
| **7 repositories with every condition** | **120** | | **44.7 (37%) (45, 45, 44)** | **56.7 (47%) (58, 56, 56)** | **63.7 (53%) (63, 62, 66)** | **56.3 (47%) (55, 55, 59)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | one python tool | 0.0 of 11 | 0.0 | 0.0 | 0.0 | 0.0 |
| `dateutil` | python tool + reference (elements used) | 0.0 of 11 | 0.0 | 0.0 | 0.0 | 0.0 |
| `dateutil` | python tool + reference (search) | 0.0 of 11 | 0.0 | 0.0 | 0.0 | 0.0 |
| `more_itertools` | one python tool | 0.0 of 19 | 0.0 | 0.0 | 0.0 | 0.0 |
| `more_itertools` | python tool + reference (elements used) | 0.0 of 19 | 0.0 | 0.0 | 0.0 | 0.0 |
| `more_itertools` | python tool + reference (search) | 0.0 of 19 | 0.0 | 0.0 | 0.0 | 0.0 |
| `networkx` | one python tool | 0.0 of 20 | 0.0 | 0.0 | 0.0 | 0.0 |
| `networkx` | python tool + reference (elements used) | 0.0 of 20 | 0.0 | 0.0 | 0.0 | 0.0 |
| `networkx` | python tool + reference (search) | 0.0 of 20 | 0.0 | 0.0 | 0.0 | 0.0 |
| `jinja2` | one python tool | 0.0 of 9 | 0.0 | 0.0 | 0.0 | 0.0 |
| `jinja2` | python tool + reference (elements used) | 0.0 of 9 | 0.0 | 0.0 | 0.0 | 0.0 |
| `jinja2` | python tool + reference (search) | 0.0 of 9 | 0.0 | 0.0 | 0.0 | 0.0 |
| `werkzeug` | one python tool | 0.0 of 16 | 0.0 | 0.0 | 0.0 | 0.0 |
| `werkzeug` | python tool + reference (elements used) | 0.0 of 16 | 0.0 | 0.0 | 0.0 | 0.0 |
| `werkzeug` | python tool + reference (search) | 0.0 of 16 | 0.0 | 0.0 | 0.0 | 0.0 |
| `packaging` | one python tool | 0.0 of 28 | 0.0 | 0.0 | 0.0 | 0.0 |
| `packaging` | python tool + reference (elements used) | 0.0 of 28 | 0.0 | 0.0 | 0.0 | 0.0 |
| `packaging` | python tool + reference (search) | 0.0 of 28 | 0.0 | 0.0 | 0.0 | 0.0 |
| `rsa` | one python tool | 0.0 of 17 | 0.0 | 0.0 | 0.0 | 0.0 |
| `rsa` | python tool + reference (elements used) | 0.0 of 17 | 0.0 | 0.0 | 0.0 | 0.0 |
| `rsa` | python tool + reference (search) | 0.0 of 17 | 0.0 | 0.0 | 0.0 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- |
| true or false | 44 | 26 (59%) | 31 (70%) | 30 (68%) | 30 (68%) |
| another value | 76 | 19 (25%) | 27 (36%) | 33 (43%) | 25 (33%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 11 | 24 | 0.041 |
| no tools | python tool + reference (elements used) | 7 | 25 | 0.0021 |
| no tools | python tool + reference (search) | 14 | 24 | 0.14 |
| one python tool | python tool + reference (elements used) | 11 | 16 | 0.44 |
| one python tool | python tool + reference (search) | 18 | 15 | 0.73 |
| python tool + reference (elements used) | python tool + reference (search) | 18 | 10 | 0.18 |
