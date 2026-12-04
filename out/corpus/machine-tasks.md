# Library questions that depend on the machine (tasks)

The code of every question ran again, twice, in its library's sandbox with the time zone `America/Los_Angeles`; the questions were verified on a machine in `CET/CEST`. The sandbox fixes the locale and the Python version. A name in the code that may read the machine is only a hint: read the code below.

| Package | Questions | Same answer | Another answer | No answer | Code names a machine read |
| --- | --- | --- | --- | --- | --- |
| `dateutil` | 11 | 11 | 0 | 0 | 2 |
| `fsspec` | 5 | 5 | 0 | 0 | 0 |
| `huggingface_hub` | 2 | 2 | 0 | 0 | 0 |
| `zipp` | 3 | 3 | 0 | 0 | 0 |
| `jmespath` | 2 | 2 | 0 | 0 | 0 |
| `mcp` | 15 | 15 | 0 | 0 | 0 |
| `more_itertools` | 19 | 19 | 0 | 0 | 0 |
| `networkx` | 20 | 20 | 0 | 0 | 0 |
| `oauthlib` | 1 | 1 | 0 | 0 | 0 |
| `jinja2` | 9 | 9 | 0 | 0 | 0 |
| `werkzeug` | 16 | 16 | 0 | 0 | 0 |
| `requests` | 4 | 4 | 0 | 0 | 0 |
| `pyasn1` | 1 | 1 | 0 | 0 | 0 |
| `distlib` | 3 | 3 | 0 | 0 | 0 |
| `packaging` | 28 | 28 | 0 | 0 | 0 |
| `attrs` | 1 | 1 | 0 | 0 | 0 |
| `jsonschema` | 1 | 1 | 0 | 0 | 0 |
| `importlib_metadata` | 4 | 4 | 0 | 0 | 0 |
| `typing_extensions` | 1 | 1 | 0 | 0 | 0 |
| `pytz` | 2 | 2 | 0 | 0 | 1 |
| `rsa` | 17 | 17 | 0 | 0 | 0 |

Together: 165 questions; 0 give another answer, 0 no answer, 0 have no verified example to run; the code of 3 names a machine read.

| Question | New runs | Code names | Kept answer | New answer | Code |
| --- | --- | --- | --- | --- | --- |
| `dateutil__dateutil-112` | same | clock | `"UTC"` | `"UTC"` | `from datetime import *; from dateutil.relativedelta import * ; from dateutil.rrule import * ; from dateutil.parser import * ; from datetime import * ; from dateutil.parser import * ; from dateutil.tz ` |
| `dateutil__dateutil-168` | same | clock | `"UTC"` | `"UTC"` | `from datetime import * ; from dateutil.tz import * ; datetime.now() ; datetime.now(tzutc()) ; datetime.now(tzutc()).tzname()` |
| `stub42__pytz-026` | same | clock | `"0:00:00"` | `"0:00:00"` | `two = FixedOffset(1380) ; str(two.dst(datetime.datetime.now()))` |
