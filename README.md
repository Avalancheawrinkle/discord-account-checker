# Discord Username Checker

Check candidate usernames from a UTF-8 text file against syntax rules. It helps review a list before using it in another workflow. Requires Python 3.11 or later.

Create `usernames.txt`:

```text
river.town
Bad Name
```

Run:

```sh
python discord_account_checker.py --input usernames.txt
```

Output:

```json
[
  {
    "line": 1,
    "username": "river.town",
    "valid": true,
    "reason": null
  },
  {
    "line": 2,
    "username": "Bad Name",
    "valid": false,
    "reason": "use only lowercase letters, numbers, underscores, and periods"
  }
]
```

Each non-empty line is checked as written; leading and trailing spaces are preserved. Empty lines are skipped, and the reported line number refers to the original file. Usernames must be 2–32 characters and use lowercase letters, numbers, underscores, or periods. Periods cannot be consecutive or at either end, and a username cannot consist only of numbers.

The JSON output reports syntax results only; it does not check account existence or availability.

<!-- refreshed: 2026-12-18 -->
