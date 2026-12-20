# Tools against no tools, on the questions of out/corpus/tasks-aimed/ (aimed1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `phi4-mini`. 7 repositories with every condition, 62 questions, 3 runs each. Right answers: no tools 18.0 (29%) (18, 18, 18); one python tool 24.0 (39%) (23, 24, 25); python tool + reference (elements used) 25.3 (41%) (25, 26, 25); python tool + reference (search) 17.0 (27%) (17, 17, 17).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 14 | none | 7.0 (7, 7, 7) | 8.0 (8, 8, 8) | 8.7 (9, 9, 8) | 6.0 (6, 6, 6) |
| `mcp` | 4 | none | none | none | none | none |
| `more_itertools` | 5 | none | 2.0 (2, 2, 2) | 1.7 (1, 2, 2) | 2.0 (2, 2, 2) | 0.0 (0, 0, 0) |
| `networkx` | 14 | none | 5.0 (5, 5, 5) | 4.0 (4, 4, 4) | 4.7 (4, 5, 5) | 2.0 (2, 2, 2) |
| `jinja2` | 3 | none | 0.0 (0, 0, 0) | 1.0 (1, 1, 1) | 1.0 (1, 1, 1) | 1.0 (1, 1, 1) |
| `werkzeug` | 13 | none | 2.0 (2, 2, 2) | 6.3 (6, 6, 7) | 4.0 (4, 4, 4) | 6.0 (6, 6, 6) |
| `packaging` | 10 | none | 2.0 (2, 2, 2) | 2.0 (2, 2, 2) | 3.0 (3, 3, 3) | 1.0 (1, 1, 1) |
| `rsa` | 3 | none | 0.0 (0, 0, 0) | 1.0 (1, 1, 1) | 2.0 (2, 2, 2) | 1.0 (1, 1, 1) |
| **7 repositories with every condition** | **62** | | **18.0 (29%) (18, 18, 18)** | **24.0 (39%) (23, 24, 25)** | **25.3 (41%) (25, 26, 25)** | **17.0 (27%) (17, 17, 17)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | one python tool | 0.0 of 14 | 0.0 | 0.0 | 0.0 | 0.0 |
| `dateutil` | python tool + reference (elements used) | 0.0 of 14 | 0.0 | 0.0 | 0.0 | 0.0 |
| `dateutil` | python tool + reference (search) | 0.0 of 14 | 0.0 | 0.0 | 0.0 | 0.0 |
| `more_itertools` | one python tool | 0.0 of 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `more_itertools` | python tool + reference (elements used) | 0.0 of 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `more_itertools` | python tool + reference (search) | 0.0 of 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `networkx` | one python tool | 0.0 of 14 | 0.0 | 0.0 | 0.0 | 0.0 |
| `networkx` | python tool + reference (elements used) | 0.0 of 14 | 0.0 | 0.0 | 0.0 | 0.0 |
| `networkx` | python tool + reference (search) | 0.0 of 14 | 0.0 | 0.0 | 0.0 | 0.0 |
| `jinja2` | one python tool | 0.0 of 3 | 0.0 | 0.0 | 0.0 | 0.0 |
| `jinja2` | python tool + reference (elements used) | 0.0 of 3 | 0.0 | 0.0 | 0.0 | 0.0 |
| `jinja2` | python tool + reference (search) | 0.0 of 3 | 0.0 | 0.0 | 0.0 | 0.0 |
| `werkzeug` | one python tool | 0.0 of 13 | 0.0 | 0.0 | 0.0 | 0.0 |
| `werkzeug` | python tool + reference (elements used) | 0.0 of 13 | 0.0 | 0.0 | 0.0 | 0.0 |
| `werkzeug` | python tool + reference (search) | 0.0 of 13 | 0.0 | 0.0 | 0.0 | 0.0 |
| `packaging` | one python tool | 0.0 of 10 | 0.0 | 0.0 | 0.0 | 0.0 |
| `packaging` | python tool + reference (elements used) | 0.0 of 10 | 0.0 | 0.0 | 0.0 | 0.0 |
| `packaging` | python tool + reference (search) | 0.0 of 10 | 0.0 | 0.0 | 0.0 | 0.0 |
| `rsa` | one python tool | 0.0 of 3 | 0.0 | 0.0 | 0.0 | 0.0 |
| `rsa` | python tool + reference (elements used) | 0.0 of 3 | 0.0 | 0.0 | 0.0 | 0.0 |
| `rsa` | python tool + reference (search) | 0.0 of 3 | 0.0 | 0.0 | 0.0 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- |
| true or false | 9 | 6 (67%) | 5 (56%) | 6 (67%) | 4 (44%) |
| another value | 53 | 12 (23%) | 18 (34%) | 19 (36%) | 13 (25%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 6 | 11 | 0.33 |
| no tools | python tool + reference (elements used) | 6 | 13 | 0.17 |
| no tools | python tool + reference (search) | 10 | 9 | 1 |
| one python tool | python tool + reference (elements used) | 7 | 9 | 0.8 |
| one python tool | python tool + reference (search) | 10 | 4 | 0.18 |
| python tool + reference (elements used) | python tool + reference (search) | 11 | 3 | 0.057 |
