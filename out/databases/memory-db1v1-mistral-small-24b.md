# Memory or skill: `mistral-small-24b` on tasks-v1 (db1v1) against the original questions (db1)

Only questions whose answer changed. "Old answer": on the changed question, the model gave the original answer, so it answered from memory. p is the exact two-sided sign test on the questions right only before or only after.

| Condition | Questions with a changed answer | Right before | Right after | Old answer | Right only before | Right only after | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| No tools | 82 | 21 (26%) | 1 (1%) | 21 (26%) | 21 | 1 | 1.1e-05 |
| One SQL tool | 82 | 78 (95%) | 72 (88%) | 4 (5%) | 7 | 1 | 0.07 |

For comparison, the questions whose answer did not change (the same question twice, so any difference is noise):

| Condition | Questions | Right before | Right after |
| --- | --- | --- | --- |
| No tools | 34 | 11 (32%) | 11 (32%) |
| One SQL tool | 34 | 32 (94%) | 32 (94%) |

## Per source

| Source | Condition | Changed | Right before | Right after | Old answer |
| --- | --- | --- | --- | --- | --- |
| `chinook` | No tools | 28 | 6 | 0 | 6 |
| `northwind` | No tools | 25 | 5 | 1 | 5 |
| `sakila` | No tools | 29 | 10 | 0 | 10 |
| `chinook` | One SQL tool | 28 | 25 | 25 | 0 |
| `northwind` | One SQL tool | 25 | 25 | 24 | 1 |
| `sakila` | One SQL tool | 29 | 28 | 23 | 3 |
