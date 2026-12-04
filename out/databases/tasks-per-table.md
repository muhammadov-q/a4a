# Exercises in plain words, from database queries

196 exercises from 3 databases. The answer of each is the verified result of a query made from a template; an LLM wrote only the request. Kept only if a second model, given the request and the schema, wrote a query that gives that answer in the sandbox. At most 6 exercises of each table were chosen, spread over its templates and columns.

| Database | Verified exercises | Chosen | Request written | Solvable from the request (kept) |
| --- | --- | --- | --- | --- |
| `chinook` | 128 | 55 | 55 | 54 |
| `northwind` | 165 | 60 | 60 | 59 |
| `sakila` | 163 | 84 | 84 | 83 |

## By template

| Template | What it asks | Chosen | Kept |
| --- | --- | --- | --- |
| rows | the number of rows of a table | 37 | 37 |
| distinct | the number of different values of a column | 82 | 82 |
| range | the smallest and the largest value of a column | 8 | 8 |
| filter | the number of rows with a column's most frequent value | 42 | 42 |
| most | along a foreign key, the parent row with the most child rows | 30 | 27 |

## By table

Tables with at least k questions kept, for k = 1 to 6: 37, 37, 37, 33, 28, 24, of 37.

| Database | Table | Verified exercises | Chosen | Kept |
| --- | --- | --- | --- | --- |
| `chinook` | Album | 6 | 6 | 6 |
| `chinook` | Artist | 3 | 3 | 3 |
| `chinook` | Customer | 24 | 6 | 6 |
| `chinook` | Employee | 22 | 6 | 5 |
| `chinook` | Genre | 3 | 3 | 3 |
| `chinook` | Invoice | 20 | 6 | 6 |
| `chinook` | InvoiceLine | 12 | 6 | 6 |
| `chinook` | MediaType | 3 | 3 | 3 |
| `chinook` | Playlist | 4 | 4 | 4 |
| `chinook` | PlaylistTrack | 7 | 6 | 6 |
| `chinook` | Track | 24 | 6 | 6 |
| `northwind` | Categories | 5 | 5 | 5 |
| `northwind` | Customers | 21 | 6 | 6 |
| `northwind` | EmployeeTerritories | 6 | 6 | 6 |
| `northwind` | Employees | 28 | 6 | 6 |
| `northwind` | Order Details | 16 | 6 | 6 |
| `northwind` | Orders | 32 | 6 | 6 |
| `northwind` | Products | 25 | 6 | 5 |
| `northwind` | Regions | 3 | 3 | 3 |
| `northwind` | Shippers | 4 | 4 | 4 |
| `northwind` | Suppliers | 18 | 6 | 6 |
| `northwind` | Territories | 7 | 6 | 6 |
| `sakila` | actor | 7 | 6 | 6 |
| `sakila` | address | 12 | 6 | 6 |
| `sakila` | category | 4 | 4 | 4 |
| `sakila` | city | 8 | 6 | 6 |
| `sakila` | country | 4 | 4 | 4 |
| `sakila` | customer | 16 | 6 | 6 |
| `sakila` | film | 26 | 6 | 6 |
| `sakila` | film_actor | 9 | 6 | 6 |
| `sakila` | film_category | 7 | 6 | 6 |
| `sakila` | inventory | 10 | 6 | 6 |
| `sakila` | language | 4 | 4 | 4 |
| `sakila` | payment | 18 | 6 | 5 |
| `sakila` | rental | 17 | 6 | 6 |
| `sakila` | staff | 14 | 6 | 6 |
| `sakila` | store | 7 | 6 | 6 |
