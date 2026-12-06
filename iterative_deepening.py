print("Name: BHUVAN A B")
print("USN: 1WN24CS064")
print()

# Iterative Deepening Search (IDS) on the 8-puzzle


def get_neighbors(state):
    neighbors = []
    zero = state.index(0)
    row, col = divmod(zero, 3)
    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            pos = r * 3 + c
            s = list(state)
            s[zero], s[pos] = s[pos], s[zero]
            neighbors.append(tuple(s))
    return neighbors


def depth_limited_search(state, goal, limit, path):
    if state == goal:
        return path
    if limit == 0:
        return None
    for nxt in get_neighbors(state):
        if nxt in path:          # avoid going back over the same state
            continue
        result = depth_limited_search(nxt, goal, limit - 1, path + [nxt])
        if result is not None:
            return result
    return None


def iterative_deepening(start, goal, max_depth=20):
    for limit in range(max_depth + 1):
        print(f"Trying depth limit = {limit} ...")
        result = depth_limited_search(start, goal, limit, [start])
        if result is not None:
            return result
    return None


def display_board(state):
    for i in range(0, 9, 3):
        print(f"{state[i]} {state[i + 1]} {state[i + 2]}")
    print()


if __name__ == "__main__":
    initial_state = (1, 2, 3, 0, 4, 6, 7, 5, 8)
    goal_state = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    path = iterative_deepening(initial_state, goal_state)

    if path:
        print(f"\nSolution found in {len(path) - 1} moves:\n")
        for step, state in enumerate(path):
            print(f"Step {step}:")
            display_board(state)
    else:
        print("No solution found.")
