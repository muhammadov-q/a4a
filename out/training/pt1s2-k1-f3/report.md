# Training data `pt1s2-k1-f3`

Teachers: qwen3-32b, qwen3-8b. Runs: dbpt1, the harness that repairs calls. Test sources: 30% of each kind, seed 2; fold 3 of 3, in which every source is tested once (fold 1 is that split).

| Source | Kind | Split | Runs used | Questions with an example | Examples | Questions to test on |
| --- | --- | --- | --- | --- | --- | --- |
| chinook | database | train | 2 | 11 | 44 |  |
| northwind | database | train | 2 | 11 | 44 |  |
| sakila | database | test | 0 | 0 | 0 | 39 tasks |

**88 examples** from 22 questions of 2 sources.
Left out: 88 questions over the limit per table; 10 runs with a wrong answer; 4 steps with a failed call.
A step whose call failed stays in the history of the later steps of its run.
Examples that repeat an earlier one are counted once.


## Questions per table (at most 1)

Of the questions with an example, at most 1 of each table of the training databases, chosen with seed 2, spread over the templates and columns; a chosen question keeps all its examples. Tables with 1 questions: 22 of 22.

| Source | Table | Questions with an example | Kept | Examples |
| --- | --- | --- | --- | --- |
| chinook | Album | 6 | 1 | 4 |
| chinook | Artist | 3 | 1 | 4 |
| chinook | Customer | 5 | 1 | 4 |
| chinook | Employee | 4 | 1 | 4 |
| chinook | Genre | 3 | 1 | 4 |
| chinook | Invoice | 6 | 1 | 4 |
| chinook | InvoiceLine | 6 | 1 | 4 |
| chinook | MediaType | 3 | 1 | 4 |
| chinook | Playlist | 4 | 1 | 4 |
| chinook | PlaylistTrack | 6 | 1 | 4 |
| chinook | Track | 6 | 1 | 4 |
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
