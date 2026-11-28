# Vote-Round

Count ranked-choice ballots using instant runoff. Enter one comma-separated ranking per line. Exact last-place ties stop for a human tiebreak.

## Run locally

Requires Python 3.9 or later. Uses only the standard library.

```sh
python3 main.py example.txt
```

You can also pipe input to standard input. Example output:

```text
Blue=2, Red=1
Winner: Blue
```
