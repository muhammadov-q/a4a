# Tools against no tools, on the questions of out/corpus/tasks-v1/ (bench2v1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `mistral-small-24b`. 7 repositories with every condition, 80 questions, 1 run each. Right answers: no tools 45 (56%); one python tool 52 (65%).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One Python tool |
| --- | --- | --- | --- | --- |
| `dateutil` | 5 | none | 2 | 4 |
| `fsspec` | 5 | none | none | none |
| `huggingface_hub` | 1 | none | none | none |
| `mcp` | 4 | none | none | none |
| `more_itertools` | 12 | none | 5 | 7 |
| `networkx` | 16 | none | 4 | 7 |
| `jinja2` | 3 | none | 3 | 1 |
| `werkzeug` | 9 | none | 8 | 9 |
| `pyasn1` | 1 | none | none | none |
| `distlib` | 3 | none | none | none |
| `packaging` | 23 | none | 15 | 15 |
| `attrs` | 1 | none | none | none |
| `jsonschema` | 1 | none | none | none |
| `pytz` | 1 | none | none | none |
| `rsa` | 12 | none | 8 | 9 |
| **7 repositories with every condition** | **80** | | **45 (56%)** | **52 (65%)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `dateutil` | one python tool | 5.0 of 5 | 4.0 | 7.0 | 1.0 | 0.0 |
| `more_itertools` | one python tool | 12.0 of 12 | 7.0 | 14.0 | 3.0 | 0.0 |
| `networkx` | one python tool | 16.0 of 16 | 7.0 | 78.0 | 64.0 | 0.0 |
| `jinja2` | one python tool | 3.0 of 3 | 1.0 | 44.0 | 42.0 | 0.0 |
| `werkzeug` | one python tool | 9.0 of 9 | 9.0 | 13.0 | 4.0 | 0.0 |
| `packaging` | one python tool | 23.0 of 23 | 15.0 | 121.0 | 101.0 | 0.0 |
| `rsa` | one python tool | 12.0 of 12 | 9.0 | 56.0 | 46.0 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One Python tool |
| --- | --- | --- | --- |
| true or false | 33 | 24 (73%) | 24 (73%) |
| another value | 47 | 21 (45%) | 28 (60%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one python tool | 11 | 18 | 0.26 |
