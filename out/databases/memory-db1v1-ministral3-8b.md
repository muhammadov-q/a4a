# Memory or skill: `ministral3-8b` on tasks-v1 (db1v1) against the original questions (db1)

Only questions whose answer changed. "Old answer": on the changed question, the model gave the original answer, so it answered from memory. p is the exact two-sided sign test on the questions right only before or only after.

| Condition | Questions with a changed answer | Right before | Right after | Old answer | Right only before | Right only after | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| No tools | 82 | 4 (5%) | 1 (1%) | 4 (5%) | 4 | 1 | 0.38 |
| One SQL tool | 82 | 62 (76%) | 62 (76%) | 1 (1%) | 4 | 4 | 1 |

For comparison, the questions whose answer did not change (the same question twice, so any difference is noise):

| Condition | Questions | Right before | Right after |
| --- | --- | --- | --- |
| No tools | 34 | 5 (15%) | 5 (15%) |
| One SQL tool | 34 | 29 (85%) | 29 (85%) |

## Per source

| Source | Condition | Changed | Right before | Right after | Old answer |
| --- | --- | --- | --- | --- | --- |
| `chinook` | No tools | 28 | 0 | 1 | 0 |
| `northwind` | No tools | 25 | 2 | 0 | 2 |
| `sakila` | No tools | 29 | 2 | 0 | 2 |
| `chinook` | One SQL tool | 28 | 23 | 23 | 0 |
| `northwind` | One SQL tool | 25 | 18 | 21 | 0 |
| `sakila` | One SQL tool | 29 | 21 | 18 | 1 |
