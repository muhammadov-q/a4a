# Tools against no tools, on each library's own documentation questions (bench2)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `phi4-mini-sft1-f3`. 2 repositories with every condition, 26 questions, 3 runs each. Right answers: no tools 13.3 (51%) (14, 13, 13); one python tool 10.3 (40%) (11, 10, 10); python tool + reference (elements used) 21.0 (81%) (21, 21, 21); python tool + reference (search) 19.7 (76%) (20, 20, 19).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 11 | 1 of 1 | none | none | none | none |
| `mcp` | 15 | 0 of 54 | none | none | none | none |
| `more_itertools` | 19 | 25 of 59 | none | none | none | none |
| `networkx` | 20 | 3 of 45 | none | none | none | none |
| `jinja2` | 9 | 11 of 58 | 5.0 (5, 5, 5) | 0.0 (0, 0, 0) | 6.0 (6, 6, 6) | 6.7 (7, 7, 6) |
| `werkzeug` | 16 | 26 of 60 | none | none | none | none |
| `packaging` | 28 | 41 of 60 | none | none | none | none |
| `rsa` | 17 | 11 of 24 | 8.3 (9, 8, 8) | 10.3 (11, 10, 10) | 15.0 (15, 15, 15) | 13.0 (13, 13, 13) |
| **2 repositories with every condition** | **26** | | **13.3 (51%) (14, 13, 13)** | **10.3 (40%) (11, 10, 10)** | **21.0 (81%) (21, 21, 21)** | **19.7 (76%) (20, 20, 19)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `jinja2` | one python tool | 9.0 of 9 | 0.0 | 244.0 | 241.0 | 0.0 |
| `jinja2` | python tool + reference (elements used) | 9.0 of 9 | 6.0 | 65.0 | 18.0 | 0.0 |
| `jinja2` | python tool + reference (search) | 9.0 of 9 | 6.7 | 100.0 | 93.3 | 0.0 |
| `rsa` | one python tool | 16.0 of 17 | 10.3 | 151.7 | 139.7 | 0.0 |
| `rsa` | python tool + reference (elements used) | 16.0 of 17 | 14.0 | 94.0 | 80.0 | 0.0 |
| `rsa` | python tool + reference (search) | 16.0 of 17 | 13.0 | 136.0 | 123.0 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- |
| true or false | 12 | 6 (50%) | 2 (17%) | 8 (67%) | 10 (83%) |
| another value | 14 | 8 (57%) | 9 (64%) | 13 (93%) | 10 (71%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 7 | 4 | 0.55 |
| no tools | python tool + reference (elements used) | 2 | 9 | 0.065 |
| no tools | python tool + reference (search) | 1 | 7 | 0.07 |
| one python tool | python tool + reference (elements used) | 0 | 10 | 0.002 |
| one python tool | python tool + reference (search) | 1 | 10 | 0.012 |
| python tool + reference (elements used) | python tool + reference (search) | 3 | 2 | 1 |
