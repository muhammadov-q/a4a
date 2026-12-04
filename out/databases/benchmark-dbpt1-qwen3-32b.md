# Tools against no tools, on the questions about each database; a row is a database (dbpt1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `qwen3-32b`. 3 repositories with every condition, 196 questions, 1 run each. Right answers: no tools 63 (32%); one sql tool 190 (97%).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One SQL tool |
| --- | --- | --- | --- | --- |
| `chinook` | 54 | none | 18 | 51 |
| `northwind` | 59 | none | 18 | 57 |
| `sakila` | 83 | none | 27 | 82 |
| **3 repositories with every condition** | **196** | | **63 (32%)** | **190 (97%)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `chinook` | one sql tool | 54.0 of 54 | 51.0 | 56.0 | 4.0 | 0.0 |
| `northwind` | one sql tool | 59.0 of 59 | 57.0 | 59.0 | 0.0 | 0.0 |
| `sakila` | one sql tool | 83.0 of 83 | 82.0 | 83.0 | 0.0 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One SQL tool |
| --- | --- | --- | --- |
| true or false | 0 | none | none |
| another value | 196 | 63 (32%) | 190 (97%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one sql tool | 0 | 127 | 1.2e-38 |
