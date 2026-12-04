# Training data `pt1s2-k4-f3`

Teachers: qwen3-32b, qwen3-8b. Runs: dbpt1, the harness that repairs calls. Test sources: 30% of each kind, seed 2; fold 3 of 3, in which every source is tested once (fold 1 is that split).

| Source | Kind | Split | Runs used | Questions with an example | Examples | Questions to test on |
| --- | --- | --- | --- | --- | --- | --- |
| chinook | database | train | 2 | 41 | 160 |  |
| northwind | database | train | 2 | 43 | 170 |  |
| sakila | database | test | 0 | 0 | 0 | 39 tasks |

**330 examples** from 84 questions of 2 sources.
Left out: 26 questions over the limit per table; 10 runs with a wrong answer; 4 steps with a failed call.
A step whose call failed stays in the history of the later steps of its run.
Examples that repeat an earlier one are counted once.


## Questions per table (at most 4)

Of the questions with an example, at most 4 of each table of the training databases, chosen with seed 2, spread over the templates and columns; a chosen question keeps all its examples. Tables with 4 questions: 18 of 22.

| Source | Table | Questions with an example | Kept | Examples |
| --- | --- | --- | --- | --- |
| chinook | Album | 6 | 4 | 16 |
| chinook | Artist | 3 | 3 | 12 |
| chinook | Customer | 5 | 4 | 17 |
| chinook | Employee | 4 | 4 | 16 |
| chinook | Genre | 3 | 3 | 12 |
| chinook | Invoice | 6 | 4 | 16 |
| chinook | InvoiceLine | 6 | 4 | 14 |
| chinook | MediaType | 3 | 3 | 12 |
| chinook | Playlist | 4 | 4 | 16 |
| chinook | PlaylistTrack | 6 | 4 | 16 |
| chinook | Track | 6 | 4 | 13 |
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
