# Tools against no tools, on the questions of out/corpus/tasks-aimed/ (aimed1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `ministral3-8b`. 7 repositories with every condition, 62 questions, 1 run each. Right answers: no tools 29 (47%); one python tool 41 (66%); python tool + reference (elements used) 56 (90%); python tool + reference (search) 49 (79%).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 14 | none | 12 | 12.0 (12, 12, 12) | 14.0 (14, 14, 14) | 14.0 (14, 14, 14) |
| `mcp` | 4 | none | none | none | none | none |
| `more_itertools` | 5 | none | 1 | 4.3 (5, 4, 4) | 3.0 (3, 3, 3) | 4.0 (4, 4, 4) |
| `networkx` | 14 | none | 6 | 10.0 (10, 10, 10) | 14.0 (14, 14, 14) | 12.7 (13, 13, 12) |
| `jinja2` | 3 | none | 1 | 1.0 (1, 1, 1) | 2.0 (2, 2, 2) | 2.0 (2, 2, 2) |
| `werkzeug` | 13 | none | 4 | 6.7 (6, 7, 7) | 11.0 (11, 11, 11) | 8.0 (7, 9, 8) |
| `packaging` | 10 | none | 4 | 4.7 (5, 5, 4) | 9.0 (9, 9, 9) | 6.3 (6, 6, 7) |
| `rsa` | 3 | none | 1 | 2.0 (2, 2, 2) | 3.0 (3, 3, 3) | 3.0 (3, 3, 3) |
| **7 repositories with every condition** | **62** | | **29 (47%)** | **41 (66%)** | **56 (90%)** | **49 (79%)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | one python tool | 14.0 of 14 | 12.0 | 90.0 | 40.0 | 0.0 |
| `dateutil` | python tool + reference (elements used) | 14.0 of 14 | 14.0 | 17.0 | 3.0 | 0.0 |
| `dateutil` | python tool + reference (search) | 14.0 of 14 | 14.0 | 40.3 | 20.3 | 0.0 |
| `more_itertools` | one python tool | 5.0 of 5 | 4.3 | 8.0 | 3.0 | 0.0 |
| `more_itertools` | python tool + reference (elements used) | 5.0 of 5 | 3.0 | 6.0 | 1.0 | 0.0 |
| `more_itertools` | python tool + reference (search) | 5.0 of 5 | 4.0 | 6.0 | 1.0 | 0.0 |
| `networkx` | one python tool | 14.0 of 14 | 10.0 | 39.7 | 17.7 | 0.0 |
| `networkx` | python tool + reference (elements used) | 14.0 of 14 | 14.0 | 16.0 | 2.0 | 0.0 |
| `networkx` | python tool + reference (search) | 14.0 of 14 | 12.7 | 27.0 | 5.0 | 0.0 |
| `jinja2` | one python tool | 3.0 of 3 | 1.0 | 8.0 | 4.0 | 0.0 |
| `jinja2` | python tool + reference (elements used) | 3.0 of 3 | 2.0 | 18.0 | 12.7 | 0.0 |
| `jinja2` | python tool + reference (search) | 2.7 of 3 | 2.0 | 10.7 | 6.3 | 0.0 |
| `werkzeug` | one python tool | 13.0 of 13 | 6.7 | 74.0 | 57.7 | 0.0 |
| `werkzeug` | python tool + reference (elements used) | 13.0 of 13 | 11.0 | 13.3 | 0.0 | 0.0 |
| `werkzeug` | python tool + reference (search) | 13.0 of 13 | 8.0 | 24.3 | 10.3 | 0.0 |
| `packaging` | one python tool | 10.0 of 10 | 4.7 | 117.3 | 66.7 | 0.0 |
| `packaging` | python tool + reference (elements used) | 10.0 of 10 | 9.0 | 10.0 | 0.0 | 0.0 |
| `packaging` | python tool + reference (search) | 10.0 of 10 | 6.3 | 32.7 | 22.7 | 0.0 |
| `rsa` | one python tool | 2.0 of 3 | 2.0 | 10.0 | 9.0 | 0.0 |
| `rsa` | python tool + reference (elements used) | 3.0 of 3 | 3.0 | 3.0 | 0.0 | 0.0 |
| `rsa` | python tool + reference (search) | 3.0 of 3 | 3.0 | 17.0 | 15.0 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- |
| true or false | 9 | 7 (78%) | 7 (78%) | 9 (100%) | 9 (100%) |
| another value | 53 | 22 (42%) | 34 (64%) | 47 (89%) | 40 (75%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 3 | 15 | 0.0075 |
| no tools | python tool + reference (elements used) | 0 | 27 | 1.5e-08 |
| no tools | python tool + reference (search) | 1 | 21 | 1.1e-05 |
| one python tool | python tool + reference (elements used) | 2 | 17 | 0.00073 |
| one python tool | python tool + reference (search) | 5 | 13 | 0.096 |
| python tool + reference (elements used) | python tool + reference (search) | 8 | 1 | 0.039 |
