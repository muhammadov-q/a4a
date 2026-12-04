# Training data `pt1s2-k4`

Teachers: qwen3-32b, qwen3-8b. Runs: dbpt1, the harness that repairs calls. Test sources: 30% of each kind, seed 2; fold 1 of 3, in which every source is tested once (fold 1 is that split).

| Source | Kind | Split | Runs used | Questions with an example | Examples | Questions to test on |
| --- | --- | --- | --- | --- | --- | --- |
| chinook | database | test | 0 | 0 | 0 | 40 tasks |
| northwind | database | train | 2 | 43 | 170 |  |
| sakila | database | train | 2 | 60 | 222 |  |

**392 examples** from 103 questions of 2 sources.
Left out: 37 questions over the limit per table; 15 runs with a wrong answer; 2 steps with a failed call.
A step whose call failed stays in the history of the later steps of its run.
Examples that repeat an earlier one are counted once.


## Questions per table (at most 4)

Of the questions with an example, at most 4 of each table of the training databases, chosen with seed 2, spread over the templates and columns; a chosen question keeps all its examples. Tables with 4 questions: 25 of 26.

| Source | Table | Questions with an example | Kept | Examples |
| --- | --- | --- | --- | --- |
| northwind | Categories | 5 | 4 | 16 |
| northwind | Customers | 6 | 4 | 16 |
| northwind | EmployeeTerritories | 5 | 4 | 16 |
| northwind | Employees | 6 | 4 | 14 |
| northwind | Order Details | 6 | 4 | 16 |
| northwind | Orders | 6 | 4 | 16 |
| northwind | Products | 5 | 4 | 16 |
| northwind | Regions | 3 | 3 | 12 |
| northwind | Shippers | 4 | 4 | 16 |
| northwind | Suppliers | 6 | 4 | 16 |
| northwind | Territories | 6 | 4 | 16 |
| sakila | actor | 6 | 4 | 16 |
| sakila | address | 6 | 4 | 16 |
| sakila | category | 4 | 4 | 16 |
| sakila | city | 6 | 4 | 14 |
| sakila | country | 4 | 4 | 16 |
| sakila | customer | 6 | 4 | 14 |
| sakila | film | 6 | 4 | 14 |
| sakila | film_actor | 6 | 4 | 14 |
| sakila | film_category | 6 | 4 | 12 |
| sakila | inventory | 5 | 4 | 16 |
| sakila | language | 4 | 4 | 14 |
| sakila | payment | 5 | 4 | 16 |
| sakila | rental | 6 | 4 | 14 |
| sakila | staff | 6 | 4 | 16 |
| sakila | store | 6 | 4 | 14 |
