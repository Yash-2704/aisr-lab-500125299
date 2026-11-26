"""Exp 8: pivot the result CSVs into the report tables 8.1-8.6 (success rates as %)."""
import csv, sys
from collections import defaultdict

R = sys.argv[1] if len(sys.argv) > 1 else 'results'
def rows(name):
    with open(f'{R}/{name}') as fh:
        return list(csv.DictReader(fh))
pct = lambda s: f'{100*float(s):.0f}'          # success rate -> percent

print('Table 8.1  robot, DOF, max reach (m), task coverage (%)')
for r in rows('01_embodiments.csv'):
    print(f"  {r['robot']:<13}{r['dof']:>3}{float(r['max_reach_m']):>8.3f}{pct(r['task_coverage']):>6}")

print('Table 8.2  joint-space replay: success %, mean path dev (cm), cube-goal err (cm)')
for r in rows('02_joint_space_transfer.csv'):
    print(f"  {r['robot']:<13}{pct(r['success_rate']):>5}{float(r['path_dev_mean_cm']):>8.1f}{float(r['cube_goal_err_cm']):>8.1f}")

print('Table 8.3  task-space transfer: success %, mean steps, median err (cm)')
for r in rows('03_task_space_transfer.csv'):
    print(f"  {r['robot']:<13}{pct(r['success_rate']):>5}{float(r['mean_steps']):>8.1f}{float(r['median_error_cm']):>8.2f}")

print('Table 8.4  learn on KUKA, deploy everywhere')
t4 = defaultdict(dict)
for r in rows('04_learn_once_deploy_many_kuka_iiwa.csv'):
    t4[r['robot']][r['policy']] = pct(r['success_rate'])
for robot, d in t4.items():
    print(f"  {robot:<13}" + ''.join(f'{d[p]:>5}' for p in
          ('expert', 'BC-agnostic', 'BC-proprio')))

print('Table 8.5  leave-one-out: success % on unseen robot')
t5 = defaultdict(dict)
for r in rows('05_multi_embodiment.csv'):
    t5[r['held_out']][(r['training'], r['obs'])] = pct(r['success_rate'])
for robot, d in t5.items():
    print(f"  {robot:<13}" + ''.join(f'{d[k]:>5}' for k in
          [('single', 'agnostic'), ('multi', 'agnostic'), ('single', 'proprio'), ('multi', 'proprio')]))

print('Table 8.6  exercise E5: task shifted towards kuka_mini')
for r in rows('E5_task_closer_kuka_mini.csv'):
    print(f"  shift {float(r['shift_m']):.2f} m  success {pct(r['success_rate'])}%  median err {float(r['median_error_cm']):.2f} cm")
