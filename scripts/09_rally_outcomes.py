#!/usr/bin/env python3
"""Tally rally outcomes from a hand-coded CSV so the scorecard also reflects who wins points.
CSV columns: rally_id,start_time,end_time,winner_side,ended_by_player,how
  how in {winner, forced_error, unforced_error, net, out, let}
usage: 09_rally_outcomes.py rallies.csv
Prints per-player: rallies ended, winners, unforced errors, and the "win share" to quote in the report.
"""
import csv, sys, collections
rows = list(csv.DictReader(open(sys.argv[1])))
by = collections.defaultdict(lambda: collections.Counter())
for r in rows:
    by[r['ended_by_player']][r['how']] += 1
print(f'{"player":12s} {"ended":>6s} {"winners":>8s} {"unforced":>9s} {"forced":>7s}')
for p, c in sorted(by.items(), key=lambda kv: -sum(kv[1].values())):
    print(f'{p:12s} {sum(c.values()):6d} {c["winner"]:8d} {c["unforced_error"]+c["net"]+c["out"]:9d} {c["forced_error"]:7d}')
sides = collections.Counter(r['winner_side'] for r in rows)
print('points by side:', dict(sides))
