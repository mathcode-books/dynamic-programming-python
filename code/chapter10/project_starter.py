"""Complete this file before reading ../practice/sec-10-05.py (model solution).
Return (optimal_value, action_list), where action 1 means work.
If no plan is possible, return (float('-inf'), None).
"""
from itertools import product

COST = [2, 1, 3, 2, 2, 1, 3]
REWARD = [5, 3, 8, 6, 7, 4, 9]
BUDGET = 7
MAX_RUN = 2

def plan(cost, reward, B, L=2):
    # TODO: validate input; define state and initial value.
    # TODO: iterate through days, generate feasible transitions.
    # TODO: keep parents and recover a feasible optimal plan.
    raise NotImplementedError

def brute(cost, reward, B, L=2):
    # TODO: enumerate binary action sequences independently.
    # TODO: check budget and consecutive work; maximize reward.
    raise NotImplementedError

if __name__ == '__main__':
    # TODO: compare optimal values; check returned plan separately.
    # Start with the first 3 days and budget 3, then use all 7 days.
    pass
