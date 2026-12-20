# Tools against no tools, on each library's own documentation questions (bench2)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `phi4-mini-sft1-f2`. 3 repositories with every condition, 67 questions, 3 runs each. Right answers: no tools 25.3 (38%) (27, 23, 26); one python tool 23.0 (34%) (22, 22, 25); python tool + reference (elements used) 42.0 (63%) (41, 42, 43); python tool + reference (search) 34.3 (51%) (35, 32, 36).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 11 | 1 of 1 | none | none | none | none |
| `mcp` | 15 | 0 of 54 | none | none | none | none |
| `more_itertools` | 19 | 25 of 59 | 8.0 (9, 7, 8) | 8.0 (8, 8, 8) | 13.7 (13, 14, 14) | 11.7 (12, 11, 12) |
| `networkx` | 20 | 3 of 45 | 3.3 (3, 3, 4) | 6.0 (6, 6, 6) | 9.7 (9, 10, 10) | 8.3 (8, 8, 9) |
| `jinja2` | 9 | 11 of 58 | none | none | none | none |
| `werkzeug` | 16 | 26 of 60 | none | none | none | none |
| `packaging` | 28 | 41 of 60 | 14.0 (15, 13, 14) | 9.0 (8, 8, 11) | 18.7 (19, 18, 19) | 14.3 (15, 13, 15) |
| `rsa` | 17 | 11 of 24 | none | none | none | none |
| **3 repositories with every condition** | **67** | | **25.3 (38%) (27, 23, 26)** | **23.0 (34%) (22, 22, 25)** | **42.0 (63%) (41, 42, 43)** | **34.3 (51%) (35, 32, 36)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `more_itertools` | one python tool | 18.0 of 19 | 7.0 | 334.3 | 284.3 | 0.0 |
| `more_itertools` | python tool + reference (elements used) | 19.0 of 19 | 13.7 | 155.0 | 84.0 | 0.0 |
| `more_itertools` | python tool + reference (search) | 18.0 of 19 | 11.7 | 189.0 | 135.3 | 0.0 |
| `networkx` | one python tool | 19.3 of 20 | 6.0 | 183.0 | 167.7 | 0.0 |
| `networkx` | python tool + reference (elements used) | 19.0 of 20 | 9.7 | 48.3 | 32.0 | 0.0 |
| `networkx` | python tool + reference (search) | 20.0 of 20 | 8.3 | 151.7 | 98.0 | 0.0 |
| `packaging` | one python tool | 23.0 of 28 | 8.0 | 546.7 | 537.3 | 0.0 |
| `packaging` | python tool + reference (elements used) | 16.7 of 28 | 11.7 | 135.0 | 83.3 | 0.0 |
| `packaging` | python tool + reference (search) | 24.0 of 28 | 11.3 | 352.0 | 341.0 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- |
| true or false | 30 | 15 (50%) | 11 (37%) | 19 (63%) | 18 (60%) |
| another value | 37 | 12 (32%) | 11 (30%) | 22 (59%) | 17 (46%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 14 | 9 | 0.4 |
| no tools | python tool + reference (elements used) | 7 | 21 | 0.013 |
| no tools | python tool + reference (search) | 8 | 16 | 0.15 |
| one python tool | python tool + reference (elements used) | 3 | 22 | 0.00016 |
| one python tool | python tool + reference (search) | 5 | 18 | 0.011 |
| python tool + reference (elements used) | python tool + reference (search) | 10 | 4 | 0.18 |
