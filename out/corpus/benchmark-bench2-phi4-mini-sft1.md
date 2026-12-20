# Tools against no tools, on each library's own documentation questions (bench2)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `phi4-mini-sft1`. 2 repositories with every condition, 27 questions, 3 runs each. Right answers: no tools 11.3 (42%) (11, 11, 12); one python tool 14.0 (52%) (14, 14, 14); python tool + reference (elements used) 13.0 (48%) (11, 13, 15); python tool + reference (search) 12.0 (44%) (11, 12, 13).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 11 | 1 of 1 | 2.0 (2, 2, 2) | 5.0 (5, 5, 5) | 3.3 (2, 4, 4) | 2.0 (1, 2, 3) |
| `mcp` | 15 | 0 of 54 | none | none | none | none |
| `more_itertools` | 19 | 25 of 59 | none | none | none | none |
| `networkx` | 20 | 3 of 45 | none | none | none | none |
| `jinja2` | 9 | 11 of 58 | none | none | none | none |
| `werkzeug` | 16 | 26 of 60 | 9.3 (9, 9, 10) | 9.0 (9, 9, 9) | 9.7 (9, 9, 11) | 10.0 (10, 10, 10) |
| `packaging` | 28 | 41 of 60 | none | none | none | none |
| `rsa` | 17 | 11 of 24 | none | none | none | none |
| **2 repositories with every condition** | **27** | | **11.3 (42%) (11, 11, 12)** | **14.0 (52%) (14, 14, 14)** | **13.0 (48%) (11, 13, 15)** | **12.0 (44%) (11, 12, 13)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | one python tool | 11.0 of 11 | 5.0 | 146.7 | 139.3 | 0.0 |
| `dateutil` | python tool + reference (elements used) | 11.0 of 11 | 3.3 | 179.0 | 173.0 | 0.0 |
| `dateutil` | python tool + reference (search) | 10.7 of 11 | 2.0 | 227.0 | 222.3 | 0.0 |
| `werkzeug` | one python tool | 14.0 of 16 | 9.0 | 55.3 | 42.7 | 0.0 |
| `werkzeug` | python tool + reference (elements used) | 13.7 of 16 | 9.3 | 122.3 | 111.3 | 0.0 |
| `werkzeug` | python tool + reference (search) | 9.3 of 16 | 7.0 | 11.7 | 1.7 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- |
| true or false | 2 | 2 (100%) | 2 (100%) | 2 (100%) | 2 (100%) |
| another value | 25 | 9 (36%) | 12 (48%) | 9 (36%) | 9 (36%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 4 | 7 | 0.55 |
| no tools | python tool + reference (elements used) | 5 | 5 | 1 |
| no tools | python tool + reference (search) | 3 | 3 | 1 |
| one python tool | python tool + reference (elements used) | 6 | 3 | 0.51 |
| one python tool | python tool + reference (search) | 6 | 3 | 0.51 |
| python tool + reference (elements used) | python tool + reference (search) | 3 | 3 | 1 |
