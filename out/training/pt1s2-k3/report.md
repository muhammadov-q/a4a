# Training data `pt1s2-k3`

Teachers: qwen3-32b, qwen3-8b. Runs: dbpt1, the harness that repairs calls. Test sources: 30% of each kind, seed 2; fold 1 of 3, in which every source is tested once (fold 1 is that split).

| Source | Kind | Split | Runs used | Questions with an example | Examples | Questions to test on |
| --- | --- | --- | --- | --- | --- | --- |
| chinook | database | test | 0 | 0 | 0 | 40 tasks |
| northwind | database | train | 2 | 33 | 132 |  |
| sakila | database | train | 2 | 45 | 174 |  |

**306 examples** from 78 questions of 2 sources.
Left out: 62 questions over the limit per table; 15 runs with a wrong answer; 2 steps with a failed call.
A step whose call failed stays in the history of the later steps of its run.
Examples that repeat an earlier one are counted once.


## Questions per table (at most 3)

Of the questions with an example, at most 3 of each table of the training databases, chosen with seed 2, spread over the templates and columns; a chosen question keeps all its examples. Tables with 3 questions: 26 of 26.

| Source | Table | Questions with an example | Kept | Examples |
| --- | --- | --- | --- | --- |
| northwind | Categories | 5 | 3 | 12 |
| northwind | Customers | 6 | 3 | 12 |
| northwind | EmployeeTerritories | 5 | 3 | 12 |
| northwind | Employees | 6 | 3 | 12 |
| northwind | Order Details | 6 | 3 | 12 |
| northwind | Orders | 6 | 3 | 12 |
| northwind | Products | 5 | 3 | 12 |
| northwind | Regions | 3 | 3 | 12 |
| northwind | Shippers | 4 | 3 | 12 |
| northwind | Suppliers | 6 | 3 | 12 |
| northwind | Territories | 6 | 3 | 12 |
| sakila | actor | 6 | 3 | 12 |
| sakila | address | 6 | 3 | 12 |
| sakila | category | 4 | 3 | 12 |
| sakila | city | 6 | 3 | 12 |
| sakila | country | 4 | 3 | 12 |
| sakila | customer | 6 | 3 | 12 |
| sakila | film | 6 | 3 | 12 |
| sakila | film_actor | 6 | 3 | 12 |
| sakila | film_category | 6 | 3 | 8 |
| sakila | inventory | 5 | 3 | 12 |
| sakila | language | 4 | 3 | 12 |
| sakila | payment | 5 | 3 | 12 |
| sakila | rental | 6 | 3 | 12 |
| sakila | staff | 6 | 3 | 12 |
| sakila | store | 6 | 3 | 10 |
