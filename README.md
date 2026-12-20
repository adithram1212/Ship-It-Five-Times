# summary.py

## What it does
Compares two log files side by side, showing the top 5 matching entries for a given field position and keyword in each.

## Why it exists
Reading raw log output by hand doesn't scale past a few lines. This turns a captured log slice into something you can actually search, count, and compare across machines — originally built to compare my own log against a partner's, using the same program.

## What you need
- Python 3 (no external libraries — no Counter, no pip installs)
- A plain-text log file with whitespace-separated fields (the kind `log show` or `journalctl` produces)

## How to run it
python3 summary.py <file1> <file2> <field_position> <keyword>

