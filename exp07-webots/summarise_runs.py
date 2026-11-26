"""Exp 7: mean and SD per setting (report tables 7.1 and 7.2)."""
import csv, statistics as st, sys
from collections import defaultdict

src = sys.argv[1] if len(sys.argv) > 1 else 'runs/summary_runs.csv'
groups = defaultdict(list)
with open(src) as fh:
    # one row per 120 s / 180 s run
    for row in csv.DictReader(fh):
        groups[row['group']].append(row)

COLS = ['mean_path_m', 'mean_speed_ms', 'mean_stuck_pct',
        'worst_stuck_pct', 'coverage_pct']
print(f"{'setting':<20}{'n':>3}" + ''.join(f'{c:>22}' for c in COLS))
for g, rows in groups.items():
    cells = []
    for c in COLS:
        v = [float(r[c]) for r in rows]
        sd = st.stdev(v) if len(v) > 1 else 0.0   # sample SD of repeats
        cells.append(f'{st.mean(v):>13.3f} +/- {sd:<5.3f}')
    print(f'{g:<20}{len(rows):>3}' + ''.join(f'{c:>22}' for c in cells))
