# Training data `pt1-k1-f2`

Teachers: qwen3-32b, qwen3-8b. Runs: dbpt1, the harness that repairs calls. Test sources: 30% of each kind, seed 1; fold 2 of 3, in which every source is tested once (fold 1 is that split).

| Source | Kind | Split | Runs used | Questions with an example | Examples | Questions to test on |
| --- | --- | --- | --- | --- | --- | --- |
| chinook | database | train | 2 | 11 | 45 |  |
| northwind | database | test | 0 | 0 | 0 | 39 tasks |
| sakila | database | train | 2 | 15 | 56 |  |

**101 examples** from 26 questions of 2 sources.
Left out: 108 questions over the limit per table; 19 runs with a wrong answer; 4 steps with a failed call.
A step whose call failed stays in the history of the later steps of its run.
Examples that repeat an earlier one are counted once.


## Questions per table (at most 1)

Of the questions with an example, at most 1 of each table of the training databases, chosen with seed 1, spread over the templates and columns; a chosen question keeps all its examples. Tables with 1 questions: 26 of 26.

| Source | Table | Questions with an example | Kept | Examples |
| --- | --- | --- | --- | --- |
| chinook | Album | 6 | 1 | 4 |
| chinook | Artist | 3 | 1 | 4 |
| chinook | Customer | 5 | 1 | 5 |
| chinook | Employee | 4 | 1 | 4 |
| chinook | Genre | 3 | 1 | 4 |
| chinook | Invoice | 6 | 1 | 4 |
| chinook | InvoiceLine | 6 | 1 | 4 |
| chinook | MediaType | 3 | 1 | 4 |
| chinook | Playlist | 4 | 1 | 4 |
| chinook | PlaylistTrack | 6 | 1 | 4 |
| chinook | Track | 6 | 1 | 4 |
| sakila | actor | 6 | 1 | 4 |
| sakila | address | 6 | 1 | 4 |
| sakila | category | 4 | 1 | 4 |
| sakila | city | 6 | 1 | 4 |
| sakila | country | 4 | 1 | 4 |
| sakila | customer | 6 | 1 | 2 |
| sakila | film | 6 | 1 | 4 |
| sakila | film_actor | 6 | 1 | 4 |
| sakila | film_category | 6 | 1 | 4 |
| sakila | inventory | 5 | 1 | 4 |
| sakila | language | 4 | 1 | 2 |
| sakila | payment | 5 | 1 | 4 |
| sakila | rental | 6 | 1 | 4 |
| sakila | staff | 6 | 1 | 4 |
| sakila | store | 6 | 1 | 4 |
