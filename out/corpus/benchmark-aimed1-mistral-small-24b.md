# Tools against no tools, on the questions of out/corpus/tasks-aimed/ (aimed1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `mistral-small-24b`. 7 repositories with every condition, 62 questions, 1 run each. Right answers: no tools 27 (44%); one python tool 36 (58%); python tool + reference (elements used) 51 (82%); python tool + reference (search) 50 (81%).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 14 | none | 9 | 11.3 (11, 12, 11) | 14.0 (14, 14, 14) | 11.7 (11, 12, 12) |
| `mcp` | 4 | none | none | none | none | none |
| `more_itertools` | 5 | none | 1 | 2.7 (3, 3, 2) | 3.7 (4, 3, 4) | 4.0 (4, 4, 4) |
| `networkx` | 14 | none | 5 | 10.3 (9, 11, 11) | 12.0 (11, 13, 12) | 13.0 (13, 13, 13) |
| `jinja2` | 3 | none | 1 | 0.7 (0, 1, 1) | 1.7 (2, 1, 2) | 1.7 (2, 1, 2) |
| `werkzeug` | 13 | none | 6 | 7.0 (6, 8, 7) | 8.3 (8, 8, 9) | 8.3 (9, 9, 7) |
| `packaging` | 10 | none | 4 | 6.3 (6, 7, 6) | 8.0 (9, 8, 7) | 9.0 (9, 9, 9) |
| `rsa` | 3 | none | 1 | 1.7 (1, 2, 2) | 2.7 (3, 2, 3) | 2.0 (2, 2, 2) |
| **7 repositories with every condition** | **62** | | **27 (44%)** | **36 (58%)** | **51 (82%)** | **50 (81%)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | one python tool | 14.0 of 14 | 11.3 | 63.0 | 51.0 | 0.0 |
| `dateutil` | python tool + reference (elements used) | 14.0 of 14 | 14.0 | 18.0 | 4.0 | 0.0 |
| `dateutil` | python tool + reference (search) | 13.0 of 14 | 11.7 | 17.7 | 5.7 | 0.0 |
| `more_itertools` | one python tool | 5.0 of 5 | 2.7 | 7.3 | 2.3 | 0.0 |
| `more_itertools` | python tool + reference (elements used) | 5.0 of 5 | 3.7 | 5.0 | 0.0 | 0.0 |
| `more_itertools` | python tool + reference (search) | 5.0 of 5 | 4.0 | 5.0 | 0.0 | 0.0 |
| `networkx` | one python tool | 14.0 of 14 | 10.3 | 35.7 | 23.3 | 0.0 |
| `networkx` | python tool + reference (elements used) | 14.0 of 14 | 12.0 | 15.0 | 1.0 | 0.0 |
| `networkx` | python tool + reference (search) | 14.0 of 14 | 13.0 | 15.0 | 1.0 | 0.0 |
| `jinja2` | one python tool | 3.0 of 3 | 0.7 | 49.7 | 48.0 | 0.0 |
| `jinja2` | python tool + reference (elements used) | 3.0 of 3 | 1.7 | 8.7 | 5.7 | 0.0 |
| `jinja2` | python tool + reference (search) | 3.0 of 3 | 1.7 | 24.3 | 22.3 | 0.0 |
| `werkzeug` | one python tool | 13.0 of 13 | 7.0 | 92.0 | 58.0 | 0.0 |
| `werkzeug` | python tool + reference (elements used) | 13.0 of 13 | 8.3 | 42.7 | 30.3 | 0.0 |
| `werkzeug` | python tool + reference (search) | 12.3 of 13 | 7.7 | 30.3 | 12.7 | 0.0 |
| `packaging` | one python tool | 10.0 of 10 | 6.3 | 14.7 | 4.7 | 0.0 |
| `packaging` | python tool + reference (elements used) | 10.0 of 10 | 8.0 | 10.0 | 0.0 | 0.0 |
| `packaging` | python tool + reference (search) | 10.0 of 10 | 9.0 | 10.0 | 0.0 | 0.0 |
| `rsa` | one python tool | 3.0 of 3 | 1.7 | 6.0 | 4.0 | 0.0 |
| `rsa` | python tool + reference (elements used) | 3.0 of 3 | 2.7 | 3.7 | 0.7 | 0.0 |
| `rsa` | python tool + reference (search) | 3.0 of 3 | 2.0 | 21.7 | 19.7 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- |
| true or false | 9 | 6 (67%) | 7 (78%) | 9 (100%) | 7 (78%) |
| another value | 53 | 21 (40%) | 29 (55%) | 42 (79%) | 43 (81%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 10 | 19 | 0.14 |
| no tools | python tool + reference (elements used) | 1 | 25 | 8e-07 |
| no tools | python tool + reference (search) | 3 | 26 | 1.5e-05 |
| one python tool | python tool + reference (elements used) | 2 | 17 | 0.00073 |
| one python tool | python tool + reference (search) | 3 | 17 | 0.0026 |
| python tool + reference (elements used) | python tool + reference (search) | 5 | 4 | 1 |
