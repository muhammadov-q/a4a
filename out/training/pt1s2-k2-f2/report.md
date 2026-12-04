# Training data `pt1s2-k2-f2`

Teachers: qwen3-32b, qwen3-8b. Runs: dbpt1, the harness that repairs calls. Test sources: 30% of each kind, seed 2; fold 2 of 3, in which every source is tested once (fold 1 is that split).

| Source | Kind | Split | Runs used | Questions with an example | Examples | Questions to test on |
| --- | --- | --- | --- | --- | --- | --- |
| chinook | database | train | 2 | 22 | 85 |  |
| northwind | database | test | 0 | 0 | 0 | 39 tasks |
| sakila | database | train | 2 | 30 | 116 |  |

**201 examples** from 52 questions of 2 sources.
Left out: 82 questions over the limit per table; 19 runs with a wrong answer; 4 steps with a failed call.
A step whose call failed stays in the history of the later steps of its run.
Examples that repeat an earlier one are counted once.


## Questions per table (at most 2)

Of the questions with an example, at most 2 of each table of the training databases, chosen with seed 2, spread over the templates and columns; a chosen question keeps all its examples. Tables with 2 questions: 26 of 26.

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
| sakila | actor | 6 | 2 | 8 |
| sakila | address | 6 | 2 | 8 |
| sakila | category | 4 | 2 | 8 |
| sakila | city | 6 | 2 | 8 |
| sakila | country | 4 | 2 | 8 |
| sakila | customer | 6 | 2 | 8 |
| sakila | film | 6 | 2 | 8 |
| sakila | film_actor | 6 | 2 | 8 |
| sakila | film_category | 6 | 2 | 6 |
| sakila | inventory | 5 | 2 | 8 |
| sakila | language | 4 | 2 | 8 |
| sakila | payment | 5 | 2 | 8 |
| sakila | rental | 6 | 2 | 8 |
| sakila | staff | 6 | 2 | 8 |
| sakila | store | 6 | 2 | 6 |
