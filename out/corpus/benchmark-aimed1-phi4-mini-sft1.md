# Tools against no tools, on the questions of out/corpus/tasks-aimed/ (aimed1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `phi4-mini-sft1`. 2 repositories with every condition, 27 questions, 3 runs each. Right answers: no tools 13.3 (49%) (13, 14, 13); one python tool 12.7 (47%) (12, 13, 13); python tool + reference (elements used) 16.0 (59%) (16, 16, 16); python tool + reference (search) 12.3 (46%) (11, 13, 13).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 14 | none | 8.0 (8, 8, 8) | 8.0 (8, 8, 8) | 7.0 (7, 7, 7) | 6.7 (6, 7, 7) |
| `mcp` | 4 | none | none | none | none | none |
| `more_itertools` | 5 | none | none | none | none | none |
| `networkx` | 14 | none | none | none | none | none |
| `jinja2` | 3 | none | none | none | none | none |
| `werkzeug` | 13 | none | 5.3 (5, 6, 5) | 4.7 (4, 5, 5) | 9.0 (9, 9, 9) | 5.7 (5, 6, 6) |
| `packaging` | 10 | none | none | none | none | none |
| `rsa` | 3 | none | none | none | none | none |
| **2 repositories with every condition** | **27** | | **13.3 (49%) (13, 14, 13)** | **12.7 (47%) (12, 13, 13)** | **16.0 (59%) (16, 16, 16)** | **12.3 (46%) (11, 13, 13)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | one python tool | 14.0 of 14 | 8.0 | 133.0 | 122.0 | 0.0 |
| `dateutil` | python tool + reference (elements used) | 14.0 of 14 | 7.0 | 288.3 | 281.3 | 0.0 |
| `dateutil` | python tool + reference (search) | 13.0 of 14 | 5.7 | 252.3 | 245.7 | 0.0 |
| `werkzeug` | one python tool | 11.0 of 13 | 4.7 | 156.0 | 150.3 | 0.0 |
| `werkzeug` | python tool + reference (elements used) | 12.0 of 13 | 8.7 | 66.0 | 55.7 | 0.0 |
| `werkzeug` | python tool + reference (search) | 13.0 of 13 | 5.7 | 109.0 | 99.3 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- |
| true or false | 7 | 4 (57%) | 2 (29%) | 2 (29%) | 2 (29%) |
| another value | 20 | 9 (45%) | 10 (50%) | 14 (70%) | 9 (45%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 4 | 3 | 1 |
| no tools | python tool + reference (elements used) | 3 | 6 | 0.51 |
| no tools | python tool + reference (search) | 8 | 6 | 0.79 |
| one python tool | python tool + reference (elements used) | 3 | 7 | 0.34 |
| one python tool | python tool + reference (search) | 8 | 7 | 1 |
| python tool + reference (elements used) | python tool + reference (search) | 9 | 4 | 0.27 |
