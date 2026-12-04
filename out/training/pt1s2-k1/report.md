# Training data `pt1s2-k1`

Teachers: qwen3-32b, qwen3-8b. Runs: dbpt1, the harness that repairs calls. Test sources: 30% of each kind, seed 2; fold 1 of 3, in which every source is tested once (fold 1 is that split).

| Source | Kind | Split | Runs used | Questions with an example | Examples | Questions to test on |
| --- | --- | --- | --- | --- | --- | --- |
| chinook | database | test | 0 | 0 | 0 | 40 tasks |
| northwind | database | train | 2 | 11 | 44 |  |
| sakila | database | train | 2 | 15 | 58 |  |

**102 examples** from 26 questions of 2 sources.
Left out: 114 questions over the limit per table; 15 runs with a wrong answer; 2 steps with a failed call.
A step whose call failed stays in the history of the later steps of its run.
Examples that repeat an earlier one are counted once.


## Questions per table (at most 1)

Of the questions with an example, at most 1 of each table of the training databases, chosen with seed 2, spread over the templates and columns; a chosen question keeps all its examples. Tables with 1 questions: 26 of 26.

| Source | Table | Questions with an example | Kept | Examples |
| --- | --- | --- | --- | --- |
| northwind | Categories | 5 | 1 | 4 |
| northwind | Customers | 6 | 1 | 4 |
| northwind | EmployeeTerritories | 5 | 1 | 4 |
| northwind | Employees | 6 | 1 | 4 |
| northwind | Order Details | 6 | 1 | 4 |
| northwind | Orders | 6 | 1 | 4 |
| northwind | Products | 5 | 1 | 4 |
| northwind | Regions | 3 | 1 | 4 |
| northwind | Shippers | 4 | 1 | 4 |
| northwind | Suppliers | 6 | 1 | 4 |
| northwind | Territories | 6 | 1 | 4 |
| sakila | actor | 6 | 1 | 4 |
| sakila | address | 6 | 1 | 4 |
| sakila | category | 4 | 1 | 4 |
| sakila | city | 6 | 1 | 4 |
| sakila | country | 4 | 1 | 4 |
| sakila | customer | 6 | 1 | 4 |
| sakila | film | 6 | 1 | 4 |
| sakila | film_actor | 6 | 1 | 4 |
| sakila | film_category | 6 | 1 | 2 |
| sakila | inventory | 5 | 1 | 4 |
| sakila | language | 4 | 1 | 4 |
| sakila | payment | 5 | 1 | 4 |
| sakila | rental | 6 | 1 | 4 |
| sakila | staff | 6 | 1 | 4 |
| sakila | store | 6 | 1 | 4 |
