import math
import random

print("Name: BHUVAN A B")
print("USN: 1WN24CS064")
print()

# Simulated Annealing for the 8-Queens problem
# State: state[c] = row of the queen in column c
# Energy h = number of attacking pairs (goal: h = 0)

N = 8


def attacking_pairs(state):
    count = 0
    for i in range(len(state)):
        for j in range(i + 1, len(state)):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                count += 1
    return count


def simulated_annealing(n, t0=50.0, alpha=0.995, t_min=1e-4, max_iter=100000):
    state = [random.randrange(n) for _ in range(n)]
    h = attacking_pairs(state)
    initial_h = h
    t = t0
    iteration = 0

    while t > t_min and h > 0 and iteration < max_iter:
        col = random.randrange(n)
        row = random.choice([r for r in range(n) if r != state[col]])
        nxt = state.copy()
        nxt[col] = row
        nh = attacking_pairs(nxt)
        delta = nh - h
        # Always accept a better state; accept a worse one with prob exp(-delta/T)
        if delta < 0 or random.random() < math.exp(-delta / t):
            state, h = nxt, nh
        t *= alpha
        iteration += 1

    return state, initial_h, h, iteration, t


def print_board(state):
    for row in range(N):
        print(" ".join("Q" if state[col] == row else "." for col in range(N)))
    print()


if __name__ == "__main__":
    random.seed(42)
    state, initial_h, final_h, iterations, temp = simulated_annealing(N)

    print(f"Initial heuristic h = {initial_h}")
    print(f"Iterations          = {iterations}")
    print(f"Final temperature   = {temp:.6f}")
    print(f"Final heuristic h   = {final_h}")
    print()
    if final_h == 0:
        print("Solution found:\n")
        print_board(state)
        print("Queen positions (row for each column):", state)
    else:
        print("No solution found in this run.")
