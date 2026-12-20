# Tools against no tools, on the questions of out/corpus/tasks-aimed/ (aimed1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `phi4-mini-sft1-f2`. 3 repositories with every condition, 29 questions, 3 runs each. Right answers: no tools 10.3 (36%) (11, 10, 10); one python tool 9.7 (33%) (8, 10, 11); python tool + reference (elements used) 17.3 (60%) (17, 18, 17); python tool + reference (search) 18.7 (64%) (17, 20, 19).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 14 | none | none | none | none | none |
| `mcp` | 4 | none | none | none | none | none |
| `more_itertools` | 5 | none | 1.7 (2, 2, 1) | 1.0 (1, 1, 1) | 2.3 (2, 3, 2) | 3.0 (3, 3, 3) |
| `networkx` | 14 | none | 5.7 (6, 5, 6) | 4.3 (4, 4, 5) | 7.0 (7, 7, 7) | 8.7 (8, 10, 8) |
| `jinja2` | 3 | none | none | none | none | none |
| `werkzeug` | 13 | none | none | none | none | none |
| `packaging` | 10 | none | 3.0 (3, 3, 3) | 4.3 (3, 5, 5) | 8.0 (8, 8, 8) | 7.0 (6, 7, 8) |
| `rsa` | 3 | none | none | none | none | none |
| **3 repositories with every condition** | **29** | | **10.3 (36%) (11, 10, 10)** | **9.7 (33%) (8, 10, 11)** | **17.3 (60%) (17, 18, 17)** | **18.7 (64%) (17, 20, 19)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `more_itertools` | one python tool | 3.0 of 5 | 1.0 | 82.0 | 81.0 | 0.0 |
| `more_itertools` | python tool + reference (elements used) | 4.0 of 5 | 2.3 | 4.0 | 0.0 | 0.0 |
| `more_itertools` | python tool + reference (search) | 5.0 of 5 | 3.0 | 6.0 | 1.0 | 0.0 |
| `networkx` | one python tool | 10.0 of 14 | 3.3 | 179.3 | 175.3 | 0.0 |
| `networkx` | python tool + reference (elements used) | 13.0 of 14 | 7.0 | 79.3 | 42.3 | 0.0 |
| `networkx` | python tool + reference (search) | 14.0 of 14 | 8.7 | 80.7 | 71.0 | 0.0 |
| `packaging` | one python tool | 8.7 of 10 | 3.3 | 104.0 | 97.7 | 0.0 |
| `packaging` | python tool + reference (elements used) | 10.0 of 10 | 8.0 | 11.7 | 1.7 | 0.0 |
| `packaging` | python tool + reference (search) | 10.0 of 10 | 7.0 | 76.0 | 67.3 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- |
| true or false | 2 | 1 (50%) | 0 (0%) | 2 (100%) | 1 (50%) |
| another value | 27 | 10 (37%) | 8 (30%) | 15 (56%) | 16 (59%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 7 | 4 | 0.55 |
| no tools | python tool + reference (elements used) | 4 | 10 | 0.18 |
| no tools | python tool + reference (search) | 3 | 9 | 0.15 |
| one python tool | python tool + reference (elements used) | 3 | 12 | 0.035 |
| one python tool | python tool + reference (search) | 4 | 13 | 0.049 |
| python tool + reference (elements used) | python tool + reference (search) | 5 | 5 | 1 |
