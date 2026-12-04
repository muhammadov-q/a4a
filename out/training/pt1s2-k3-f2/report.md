# Training data `pt1s2-k3-f2`

Teachers: qwen3-32b, qwen3-8b. Runs: dbpt1, the harness that repairs calls. Test sources: 30% of each kind, seed 2; fold 2 of 3, in which every source is tested once (fold 1 is that split).

| Source | Kind | Split | Runs used | Questions with an example | Examples | Questions to test on |
| --- | --- | --- | --- | --- | --- | --- |
| chinook | database | train | 2 | 33 | 129 |  |
| northwind | database | test | 0 | 0 | 0 | 39 tasks |
| sakila | database | train | 2 | 45 | 174 |  |

**303 examples** from 78 questions of 2 sources.
Left out: 56 questions over the limit per table; 19 runs with a wrong answer; 4 steps with a failed call.
A step whose call failed stays in the history of the later steps of its run.
Examples that repeat an earlier one are counted once.


## Questions per table (at most 3)

Of the questions with an example, at most 3 of each table of the training databases, chosen with seed 2, spread over the templates and columns; a chosen question keeps all its examples. Tables with 3 questions: 26 of 26.

| Source | Table | Questions with an example | Kept | Examples |
| --- | --- | --- | --- | --- |
| chinook | Album | 6 | 3 | 12 |
| chinook | Artist | 3 | 3 | 12 |
| chinook | Customer | 5 | 3 | 12 |
| chinook | Employee | 4 | 3 | 12 |
| chinook | Genre | 3 | 3 | 12 |
| chinook | Invoice | 6 | 3 | 12 |
| chinook | InvoiceLine | 6 | 3 | 10 |
| chinook | MediaType | 3 | 3 | 12 |
| chinook | Playlist | 4 | 3 | 12 |
| chinook | PlaylistTrack | 6 | 3 | 12 |
| chinook | Track | 6 | 3 | 11 |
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
