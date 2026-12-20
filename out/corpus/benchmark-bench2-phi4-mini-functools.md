# Tools against no tools, on each library's own documentation questions (bench2)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `phi4-mini-functools`. 7 repositories with every condition, 120 questions, 3 runs each. Right answers: one python tool 41.0 (34%) (39, 44, 40); python tool + reference (search) 42.7 (36%) (44, 43, 41).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | One Python tool | Python tool + reference (search) |
| --- | --- | --- | --- | --- |
| `dateutil` | 11 | 1 of 1 | 2.0 (2, 2, 2) | 2.0 (2, 2, 2) |
| `mcp` | 15 | 0 of 54 | none | none |
| `more_itertools` | 19 | 25 of 59 | 7.0 (7, 7, 7) | 7.7 (8, 6, 9) |
| `networkx` | 20 | 3 of 45 | 5.3 (4, 5, 7) | 3.0 (4, 3, 2) |
| `jinja2` | 9 | 11 of 58 | 3.3 (3, 4, 3) | 7.0 (8, 7, 6) |
| `werkzeug` | 16 | 26 of 60 | 6.3 (7, 7, 5) | 6.0 (6, 6, 6) |
| `packaging` | 28 | 41 of 60 | 13.3 (13, 15, 12) | 12.0 (12, 13, 11) |
| `rsa` | 17 | 11 of 24 | 3.7 (3, 4, 4) | 5.0 (4, 6, 5) |
| **7 repositories with every condition** | **120** | | **41.0 (34%) (39, 44, 40)** | **42.7 (36%) (44, 43, 41)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | one python tool | 3.3 of 11 | 1.0 | 3.3 | 2.3 | 0.0 |
| `dateutil` | python tool + reference (search) | 3.0 of 11 | 1.0 | 3.7 | 2.7 | 0.0 |
| `more_itertools` | one python tool | 6.7 of 19 | 2.0 | 8.0 | 4.0 | 0.7 |
| `more_itertools` | python tool + reference (search) | 3.3 of 19 | 1.3 | 4.3 | 3.0 | 0.0 |
| `networkx` | one python tool | 9.0 of 20 | 3.0 | 9.7 | 4.7 | 0.0 |
| `networkx` | python tool + reference (search) | 5.0 of 20 | 1.0 | 6.0 | 2.3 | 0.0 |
| `jinja2` | one python tool | 4.0 of 9 | 1.3 | 5.7 | 5.7 | 0.0 |
| `jinja2` | python tool + reference (search) | 0.0 of 9 | 0.0 | 0.0 | 0.0 | 0.0 |
| `werkzeug` | one python tool | 7.7 of 16 | 3.7 | 8.7 | 5.7 | 0.0 |
| `werkzeug` | python tool + reference (search) | 3.7 of 16 | 2.3 | 3.7 | 3.7 | 0.0 |
| `packaging` | one python tool | 11.7 of 28 | 4.7 | 14.0 | 11.7 | 0.0 |
| `packaging` | python tool + reference (search) | 8.7 of 28 | 4.0 | 12.0 | 10.3 | 0.0 |
| `rsa` | one python tool | 4.0 of 17 | 0.7 | 5.0 | 2.0 | 0.3 |
| `rsa` | python tool + reference (search) | 6.0 of 17 | 2.0 | 7.7 | 6.3 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | One Python tool | Python tool + reference (search) |
| --- | --- | --- | --- |
| true or false | 44 | 22 (50%) | 24 (55%) |
| another value | 76 | 17 (22%) | 20 (26%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| one python tool | python tool + reference (search) | 17 | 22 | 0.52 |
