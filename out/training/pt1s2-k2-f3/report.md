# Training data `pt1s2-k2-f3`

Teachers: qwen3-32b, qwen3-8b. Runs: dbpt1, the harness that repairs calls. Test sources: 30% of each kind, seed 2; fold 3 of 3, in which every source is tested once (fold 1 is that split).

| Source | Kind | Split | Runs used | Questions with an example | Examples | Questions to test on |
| --- | --- | --- | --- | --- | --- | --- |
| chinook | database | train | 2 | 22 | 85 |  |
| northwind | database | train | 2 | 22 | 88 |  |
| sakila | database | test | 0 | 0 | 0 | 39 tasks |

**173 examples** from 44 questions of 2 sources.
Left out: 66 questions over the limit per table; 10 runs with a wrong answer; 4 steps with a failed call.
A step whose call failed stays in the history of the later steps of its run.
Examples that repeat an earlier one are counted once.


## Questions per table (at most 2)

Of the questions with an example, at most 2 of each table of the training databases, chosen with seed 2, spread over the templates and columns; a chosen question keeps all its examples. Tables with 2 questions: 22 of 22.

| Source | Table | Questions with an example | Kept | Examples |
| --- | --- | --- | --- | --- |
| chinook | Album | 6 | 2 | 8 |
| chinook | Artist | 3 | 2 | 8 |
| chinook | Customer | 5 | 2 | 8 |
| chinook | Employee | 4 | 2 | 8 |
| chinook | Genre | 3 | 2 | 8 |
| chinook | Invoice | 6 | 2 | 8 |
| chinook | InvoiceLine | 6 | 2 | 6 |
| chinook | MediaType | 3 | 2 | 8 |
| chinook | Playlist | 4 | 2 | 8 |
| chinook | PlaylistTrack | 6 | 2 | 8 |
| chinook | Track | 6 | 2 | 7 |
| northwind | Categories | 5 | 2 | 8 |
| northwind | Customers | 6 | 2 | 8 |
| northwind | EmployeeTerritories | 5 | 2 | 8 |
| northwind | Employees | 6 | 2 | 8 |
| northwind | Order Details | 6 | 2 | 8 |
| northwind | Orders | 6 | 2 | 8 |
| northwind | Products | 5 | 2 | 8 |
| northwind | Regions | 3 | 2 | 8 |
| northwind | Shippers | 4 | 2 | 8 |
| northwind | Suppliers | 6 | 2 | 8 |
| northwind | Territories | 6 | 2 | 8 |
