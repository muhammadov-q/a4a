# Tools against no tools, on the questions about each database; a row is a database (db1)

A tool call that the model wrote as text is run as a call, and the Python tool's output is shown as text.

Model `phi4-mini-functools`. 3 repositories with every condition, 118 questions, 3 runs each. Right answers: no tools 4.0 (3%) (4, 4, 4); one sql tool 16.7 (14%) (17, 16, 17).

A cell is the number of right answers: the mean of the runs, then each run in brackets.

| Package | Questions | Tools accepted | No tools | One SQL tool |
| --- | --- | --- | --- | --- |
| `chinook` | 40 | none | 1.0 (1, 1, 1) | 5.0 (5, 5, 5) |
| `northwind` | 39 | none | 1.0 (1, 1, 1) | 5.3 (5, 5, 6) |
| `sakila` | 39 | none | 2.0 (2, 2, 2) | 6.3 (7, 6, 6) |
| **3 repositories with every condition** | **118** | | **4.0 (3%) (4, 4, 4)** | **16.7 (14%) (17, 16, 17)** |

## How the tools were used

Means over the runs.

| Package | Condition | Questions with a tool call | Right among those | Tool calls | Calls that gave an error | Calls written as text, and run |
| --- | --- | --- | --- | --- | --- | --- |
| `chinook` | one sql tool | 21.3 of 40 | 5.0 | 24.7 | 10.3 | 0.0 |
| `northwind` | one sql tool | 25.7 of 39 | 5.3 | 26.7 | 6.7 | 0.0 |
| `sakila` | one sql tool | 17.7 of 39 | 6.3 | 18.7 | 0.3 | 0.0 |

## By kind of answer

First run. A true-or-false question can be answered right by guessing half of the time.

| The answer is | Questions | No tools | One SQL tool |
| --- | --- | --- | --- |
| true or false | 0 | none | none |
| another value | 118 | 4 (3%) | 17 (14%) |

## Question by question

First run. p is the exact two-sided sign test on the questions that only one of the two got right.

| A | B | Only A right | Only B right | p |
| --- | --- | --- | --- | --- |
| no tools | one sql tool | 3 | 16 | 0.0044 |
