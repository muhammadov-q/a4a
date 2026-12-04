# Training data `pt1s2-k4-f2`

Teachers: qwen3-32b, qwen3-8b. Runs: dbpt1, the harness that repairs calls. Test sources: 30% of each kind, seed 2; fold 2 of 3, in which every source is tested once (fold 1 is that split).

| Source | Kind | Split | Runs used | Questions with an example | Examples | Questions to test on |
| --- | --- | --- | --- | --- | --- | --- |
| chinook | database | train | 2 | 41 | 160 |  |
| northwind | database | test | 0 | 0 | 0 | 39 tasks |
| sakila | database | train | 2 | 60 | 222 |  |

**382 examples** from 101 questions of 2 sources.
Left out: 33 questions over the limit per table; 19 runs with a wrong answer; 4 steps with a failed call.
A step whose call failed stays in the history of the later steps of its run.
Examples that repeat an earlier one are counted once.


## Questions per table (at most 4)

Of the questions with an example, at most 4 of each table of the training databases, chosen with seed 2, spread over the templates and columns; a chosen question keeps all its examples. Tables with 4 questions: 23 of 26.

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
