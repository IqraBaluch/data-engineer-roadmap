<p align="center"><img src="assets/banner.svg" alt="Data Engineering Roadmap"></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-fundamentals-3776AB?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Focus-Data%20Engineering-6d5dfc">
  <img src="https://img.shields.io/badge/Topics%20done-15%20of%2018-2EA44F">
  <img src="https://img.shields.io/badge/SQL-started-336791?logo=postgresql&logoColor=white">
  <img src="https://img.shields.io/badge/Status-active-5eead4">
</p>

<p align="center">
  Working notes, drills and projects while I build a strong foundation for data engineering:<br>
  clean Python, problem solving, and explaining my code clearly.
</p>

<p align="center"><img src="assets/roadmap.svg" alt="Roadmap: Python, SQL, PySpark, Pipelines and Cloud, Projects"></p>

## Python progress

| # | Topic | Status |
|:-:|-------|:------:|
| 1 | Setup, print, variables, types, arithmetic | ✅ Done |
| 2 | Strings: indexing, slicing, methods, f-strings | ✅ Done |
| 3 | Booleans, if / elif / else | ✅ Done |
| 4 | Functions | ✅ Done |
| 5 | Loops: for, while, break, continue | ✅ Done |
| 6 | Lists | ✅ Done |
| 7 | Lists II: 2D lists, sorting, loop patterns | ✅ Done |
| 8 | Tuples, unpacking, enumerate, zip | ✅ Done |
| 9 | Dictionaries: lookup, counting pattern, hash-map idea | ✅ Done |
| 10 | Sets: unique items, fast membership, set problems | ✅ Done |
| 11 | Comprehensions, sorted(key=), lambda | ✅ Done |
| 12 | collections: Counter, defaultdict, deque | ✅ Done |
| 13 | Big-O, edge cases, dry-running, the 5-step method | ✅ Done |
| 14 | Prefix sums and running totals | ✅ Done |
| 15 | 2D arrays: bounds, traversal, rotation, spiral | ✅ Done |
| 16 | Hash-map patterns: complements, grouping, two-way mappings | In progress |
| 17 | Files, CSV, JSON, exceptions, and modules | In progress |
| 18 | Interview strings and CSV anomaly finder | Upcoming |

### Day 19: File-processing drills

- [CSV processing](<Python/01.Python_Basics/19.Files, CSV, JSON, errors, modules/1.read_csv.py>) counts valid orders, totals amounts by customer, and writes clean and rejected rows to separate files. It imports `safe_int()` from `utils.py` and handles a missing input file.
- [JSON orders](<Python/01.Python_Basics/19.Files, CSV, JSON, errors, modules/2.read_json.py>) loads a list of orders and sums their amounts.
- [Exception handling](<Python/01.Python_Basics/19.Files, CSV, JSON, errors, modules/3.raise_and_finally.py>) raises and catches a `ValueError` for a negative amount and uses `finally` to report that validation ended.
- [Path handling](<Python/01.Python_Basics/19.Files, CSV, JSON, errors, modules/4.pathlib_paths.py>) uses `pathlib` to find the input CSV alongside the script.

Run the CSV and JSON drills from the Day 19 folder so they can find their sample inputs.

## SQL progress

| # | Topic | Status |
|:-:|-------|:------:|
| 1 | Query execution order, filtering, NULL logic | ✅ Done |
| 2 | Aggregation, GROUP BY, HAVING, conditional aggregation | ✅ Done |
| 3 | Joins I: inner/outer joins, ON vs WHERE, anti-join | ✅ Done |

More SQL topics follow: joins, window functions and query tuning.

## What's inside every topic

| | |
|---|---|
| 📝 **Notes as code** | Short files that show one idea at a time, with comments |
| 🧪 **Drills** | Small exercises tested with several values, including boundaries |
| 🛠️ **Mini project** | A small program per topic: a name cleaner, a receipt printer, a storage decision tree |

## How I work

1. **Plan first:** restate the problem, write examples, sketch the steps as comments.
2. **Test the edges:** boundaries and special cases, not just the happy path.
3. **Explain it aloud:** what it is, why I use it, one detail.
4. **Review and redo:** earlier topics return in later exercises.

## Run a file

```bash
python path/to/file.py
```

Requires Python 3.

## About me

Data engineer working with Microsoft Fabric using Python, PySpark and SQL.
Profile: [github.com/IqraBaluch](https://github.com/IqraBaluch)