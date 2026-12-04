# Tools against no tools, on the questions about each database; a row is a database (dbpt1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `qwen3-8b`. 3 repositories with every condition, 196 questions, 1 run each. Right answers: no tools 27 (14%); one sql tool 180 (92%).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One SQL tool |
| --- | --- | --- | --- | --- |
| `chinook` | 54 | none | 3 | 50 |
| `northwind` | 59 | none | 10 | 58 |
| `sakila` | 83 | none | 14 | 72 |
| **3 repositories with every condition** | **196** | | **27 (14%)** | **180 (92%)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `chinook` | one sql tool | 54.0 of 54 | 50.0 | 59.0 | 4.0 | 0.0 |
| `northwind` | one sql tool | 59.0 of 59 | 58.0 | 60.0 | 1.0 | 0.0 |
| `sakila` | one sql tool | 83.0 of 83 | 72.0 | 84.0 | 1.0 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One SQL tool |
| --- | --- | --- | --- |
| true or false | 0 | none | none |
| another value | 196 | 27 (14%) | 180 (92%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one sql tool | 3 | 156 | 1.8e-42 |
