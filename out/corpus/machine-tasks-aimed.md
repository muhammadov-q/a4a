# Library questions that depend on the machine (tasks-aimed)

The code of every question ran again, twice, in its library's sandbox with the time zone `America/Los_Angeles`; the questions were verified on a machine in `CET/CEST`. The sandbox fixes the locale and the Python version. A name in the code that may read the machine is only a hint: read the code below.

| Package | Questions | Same answer | Another answer | No answer | Code names a machine read |
| --- | --- | --- | --- | --- | --- |
| `dateutil` | 14 | 12 | 2 | 0 | 3 |
| `mcp` | 4 | 4 | 0 | 0 | 0 |
| `more_itertools` | 5 | 5 | 0 | 0 | 0 |
| `networkx` | 14 | 14 | 0 | 0 | 0 |
| `jinja2` | 3 | 3 | 0 | 0 | 0 |
| `werkzeug` | 13 | 13 | 0 | 0 | 0 |
| `packaging` | 10 | 10 | 0 | 0 | 1 |
| `rsa` | 3 | 3 | 0 | 0 | 0 |

Together: 66 questions; 2 give another answer, 0 no answer, 0 have no verified example to run; the code of 4 names a machine read.

| Question | New runs | Code names | Kept answer | New answer | Code |
| --- | --- | --- | --- | --- | --- |
| `dateutil__dateutil-named-009` | same | local time zone | `false` | `false` | `from dateutil.tz import tzfile ; import datetime ; tz = tzfile('/etc/localtime') ; date = datetime.datetime(2023, 11, 5, 1, 30) ; ambiguous = tz.is_ambiguous(date) ; ambiguous` |
| `dateutil__dateutil-target-011` | moved | local time zone | `2.0` | `-7.0` | `from datetime import datetime ; from dateutil.tz import tzlocal ; dt = datetime(2023, 6, 15, 12, 0, 0) ; offset = tzlocal().utcoffset(dt) ; result = offset.total_seconds() / 3600 ; result` |
| `dateutil__dateutil-target-022` | moved | local time zone | `true` | `false` | `from datetime import datetime ; from dateutil.tz import tzlocal ; dt = datetime(2023, 10, 29, 2, 30) ; tz = tzlocal() ; result = tz.is_ambiguous(dt) ; result` |
| `pypa__packaging-target-026` | same | platform | `["macosx_27_0_arm64", "macosx_27_0_universal2", "macosx_26_0` | `["macosx_27_0_arm64", "macosx_27_0_universal2", "macosx_26_0` | `from packaging.tags import platform_tags ; list(platform_tags())` |
