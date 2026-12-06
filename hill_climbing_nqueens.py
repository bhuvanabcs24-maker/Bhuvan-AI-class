import random

print("Name: BHUVAN A B")
print("USN: 1WN24CS064")
print()

# Hill Climbing (steepest ascent) for the N-Queens problem
# State: state[c] = row of the queen in column c
# Heuristic h = number of pairs of queens that attack each other (goal: h = 0)

N = 8


def attacking_pairs(state):
    count = 0
    for i in range(len(state)):
        for j in range(i + 1, len(state)):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                count += 1
    return count


def best_neighbor(state):
    best_state, best_h = None, None
    for col in range(N):
        for row in range(N):
            if row == state[col]:
                continue
            nxt = state.copy()
            nxt[col] = row
            h = attacking_pairs(nxt)
            if best_h is None or h < best_h:
                best_state, best_h = nxt, h
    return best_state, best_h


def hill_climbing(state):
    h = attacking_pairs(state)
    steps = 0
    while h > 0:
        nxt, nh = best_neighbor(state)
        if nh >= h:          # no better neighbour -> local maximum / plateau
            break
        state, h = nxt, nh
        steps += 1
    return state, h, steps


def print_board(state):
    for row in range(N):
        print(" ".join("Q" if state[col] == row else "." for col in range(N)))
    print()


if __name__ == "__main__":
    random.seed(1)
    restart = 0
    while True:
        restart += 1
        start = [random.randrange(N) for _ in range(N)]
        print(f"Restart {restart}: initial heuristic h = {attacking_pairs(start)}")
        final, h, steps = hill_climbing(start)
        print(f"  steps = {steps}, final heuristic h = {h}")
        if h == 0:
            print(f"\nSolution found after {restart} restart(s):\n")
            print_board(final)
            print("Queen positions (row for each column):", final)
            break
