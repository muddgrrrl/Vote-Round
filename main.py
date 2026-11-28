import argparse
import sys
from pathlib import Path
import collections
import csv
import io

parser = argparse.ArgumentParser(description='Count ranked-choice ballots using instant runoff. Enter one comma-separated ranking per line. Exact last-place ties stop for a human tiebreak.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    ballots = [[c.strip() for c in row] for row in csv.reader(io.StringIO(data)) if row]
    if any('' in row or len(set(row)) != len(row) for row in ballots):
        raise ValueError('Ballots must contain distinct nonempty candidates')
    active = set(c for row in ballots for c in row)
    while active:
        votes = collections.Counter({c: 0 for c in active})
        for row in ballots:
            choice = next((c for c in row if c in active), None)
            if choice:
                votes[choice] += 1
        print(', '.join(f'{c}={votes[c]}' for c in sorted(active)))
        leader = max(votes, key=votes.get)
        if votes[leader] * 2 > sum(votes.values()):
            print('Winner:', leader)
            break
        lowest = sorted(c for c in active if votes[c] == min(votes.values()))
        if len(lowest) > 1:
            print('Tiebreak required:', ', '.join(lowest))
            break
        active.remove(lowest[0])
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
