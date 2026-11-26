# Experiment 7 – Webots notes

Webots R2025a on Windows 11; Python 3.12 for the batch runner and analysis (see `runs/environment.txt`).
Only result CSVs and figures are committed; the simulator project is the course repository `webots-robotics-sim`.

Runs were launched in batch with the repository's `tools/run_experiment.py` (headless Webots), one run per name below:

- Part A, e-puck swarm, 120 s: `swarm_default_r1..r3`, cruise-speed sweep `swarm_cruise-{0.2,0.4,0.6,0.8,1.0}_r1..r3` (Exercise 1), low-friction `swarm_slippery_r1..r3` (friction 0.2).
- Part B, Pioneer 3-DX + lidar, 180 s: `pioneer_default`, safety bubble `pioneer_bubble-{0.15,0.9}`, `pioneer_slippery` (friction 0.2).

Per-run metrics: `runs/summary_runs.csv`; mean and SD per setting: `runs/summary_by_setting.csv`; console log: `runs/batch_log.txt`.

Notes
- The first batch attempt failed with `re.error: bad escape \A` in `tools/run_experiment.py` (a Windows path in the `re.sub` replacement string); after fixing it the batch was re-run (log kept in `runs/batch_log.txt`).
- Repeats r1–r3 came out identical (SD = 0): the Webots runs were deterministic on this machine.
