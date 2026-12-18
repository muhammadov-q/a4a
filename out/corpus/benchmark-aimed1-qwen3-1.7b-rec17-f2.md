# Tools against no tools, on the questions of out/corpus/tasks-aimed/ (aimed1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `qwen3-1.7b-rec17-f2`. 3 repositories with every condition, 29 questions, 3 runs each. Right answers: no tools 4.0 (14%) (4, 4, 4); one python tool 13.0 (45%) (13, 13, 13); python tool + reference (elements used) 17.0 (59%) (17, 17, 17); python tool + reference (search) 14.0 (48%) (14, 14, 14).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | 14 | none | none | none | none | none |
| `mcp` | 4 | none | none | none | none | none |
| `more_itertools` | 5 | none | 0.0 (0, 0, 0) | 2.3 (3, 2, 2) | 2.0 (2, 2, 2) | 2.0 (2, 2, 2) |
| `networkx` | 14 | none | 4.0 (4, 4, 4) | 6.7 (6, 7, 7) | 8.0 (8, 8, 8) | 8.7 (9, 8, 9) |
| `jinja2` | 3 | none | none | none | none | none |
| `werkzeug` | 13 | none | none | none | none | none |
| `packaging` | 10 | none | 0.0 (0, 0, 0) | 4.0 (4, 4, 4) | 7.0 (7, 7, 7) | 3.3 (3, 4, 3) |
| `rsa` | 3 | none | none | none | none | none |
| **3 repositories with every condition** | **29** | | **4.0 (14%) (4, 4, 4)** | **13.0 (45%) (13, 13, 13)** | **17.0 (59%) (17, 17, 17)** | **14.0 (48%) (14, 14, 14)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `more_itertools` | one python tool | 5.0 of 5 | 2.3 | 56.0 | 54.7 | 0.0 |
| `more_itertools` | python tool + reference (elements used) | 5.0 of 5 | 2.0 | 74.0 | 32.0 | 0.0 |
| `more_itertools` | python tool + reference (search) | 5.0 of 5 | 2.0 | 96.0 | 80.7 | 0.0 |
| `networkx` | one python tool | 13.7 of 14 | 6.7 | 92.0 | 85.0 | 0.0 |
| `networkx` | python tool + reference (elements used) | 14.0 of 14 | 8.0 | 42.0 | 30.0 | 0.0 |
| `networkx` | python tool + reference (search) | 14.0 of 14 | 8.7 | 106.7 | 97.7 | 0.0 |
| `packaging` | one python tool | 9.3 of 10 | 4.0 | 104.3 | 100.0 | 0.0 |
| `packaging` | python tool + reference (elements used) | 10.0 of 10 | 7.0 | 89.7 | 83.7 | 0.0 |
| `packaging` | python tool + reference (search) | 10.0 of 10 | 3.3 | 147.0 | 142.7 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool | Python tool + reference (elements used) | Python tool + reference (search) |
| --- | --- | --- | --- | --- | --- |
| true or false | 2 | 1 (50%) | 0 (0%) | 2 (100%) | 1 (50%) |
| another value | 27 | 3 (11%) | 13 (48%) | 15 (56%) | 13 (48%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 1 | 10 | 0.012 |
| no tools | python tool + reference (elements used) | 2 | 15 | 0.0023 |
| no tools | python tool + reference (search) | 0 | 10 | 0.002 |
| one python tool | python tool + reference (elements used) | 5 | 9 | 0.42 |
| one python tool | python tool + reference (search) | 5 | 6 | 1 |
| python tool + reference (elements used) | python tool + reference (search) | 7 | 4 | 0.55 |
