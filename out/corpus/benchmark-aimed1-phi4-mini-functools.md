# Tools against no tools, on the questions of out/corpus/tasks-aimed/ (aimed1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `phi4-mini-functools`. 7 repositories with every condition, 62 questions, 3 runs each. Right answers: one python tool 13.0 (21%) (13, 14, 12); python tool + reference (search) 14.3 (23%) (12, 17, 14).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | One Python tool | Python tool + reference (search) |
| --- | --- | --- | --- | --- |
| `dateutil` | 14 | none | 5.3 (5, 6, 5) | 6.3 (7, 6, 6) |
| `mcp` | 4 | none | none | none |
| `more_itertools` | 5 | none | 0.0 (0, 0, 0) | 0.0 (0, 0, 0) |
| `networkx` | 14 | none | 2.7 (3, 3, 2) | 3.0 (2, 4, 3) |
| `jinja2` | 3 | none | 0.0 (0, 0, 0) | 0.0 (0, 0, 0) |
| `werkzeug` | 13 | none | 2.3 (2, 3, 2) | 2.3 (1, 3, 3) |
| `packaging` | 10 | none | 1.7 (2, 1, 2) | 2.0 (1, 3, 2) |
| `rsa` | 3 | none | 1.0 (1, 1, 1) | 0.7 (1, 1, 0) |
| **7 repositories with every condition** | **62** | | **13.0 (21%) (13, 14, 12)** | **14.3 (23%) (12, 17, 14)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | one python tool | 5.0 of 14 | 2.0 | 6.0 | 4.0 | 1.0 |
| `dateutil` | python tool + reference (search) | 3.7 of 14 | 2.3 | 12.7 | 11.7 | 0.0 |
| `more_itertools` | one python tool | 2.0 of 5 | 0.0 | 3.0 | 2.0 | 0.0 |
| `more_itertools` | python tool + reference (search) | 2.0 of 5 | 0.0 | 2.7 | 1.0 | 0.0 |
| `networkx` | one python tool | 3.3 of 14 | 0.0 | 4.7 | 4.7 | 0.0 |
| `networkx` | python tool + reference (search) | 3.7 of 14 | 1.0 | 3.7 | 1.3 | 0.0 |
| `jinja2` | one python tool | 0.0 of 3 | 0.0 | 0.0 | 0.0 | 0.0 |
| `jinja2` | python tool + reference (search) | 0.0 of 3 | 0.0 | 0.0 | 0.0 | 0.0 |
| `werkzeug` | one python tool | 5.7 of 13 | 0.7 | 6.7 | 4.7 | 0.0 |
| `werkzeug` | python tool + reference (search) | 1.0 of 13 | 0.3 | 1.7 | 1.3 | 0.0 |
| `packaging` | one python tool | 5.3 of 10 | 0.7 | 5.3 | 3.3 | 0.0 |
| `packaging` | python tool + reference (search) | 5.0 of 10 | 0.0 | 5.7 | 5.0 | 0.0 |
| `rsa` | one python tool | 0.0 of 3 | 0.0 | 0.0 | 0.0 | 0.0 |
| `rsa` | python tool + reference (search) | 2.0 of 3 | 0.7 | 2.0 | 2.0 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | One Python tool | Python tool + reference (search) |
| --- | --- | --- | --- |
| true or false | 9 | 4 (44%) | 5 (56%) |
| another value | 53 | 9 (17%) | 7 (13%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| one python tool | python tool + reference (search) | 5 | 4 | 1 |
