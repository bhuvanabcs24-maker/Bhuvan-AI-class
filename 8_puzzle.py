print("Name: BHUVAN A B")
print("USN: 1WN24CS064")
print()

def get_neighbors(state):
    neighbors = []
    zero_pos = state.index(0)
    row, col = divmod(zero_pos, 3)
    moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for dr, dc in moves:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            state_list = list(state)
            state_list[zero_pos], state_list[new_pos] = state_list[new_pos], state_list[zero_pos]
            neighbors.append(tuple(state_list))
    return neighbors

def dfs(initial_state, goal_state, max_depth=3):
    stack = [(initial_state, [initial_state])]
    visited = {initial_state: 0}
    while stack:
        current, path = stack.pop()
        if current == goal_state:
            return path
        if len(path) - 1 < max_depth:
            for neighbor in get_neighbors(current):
                if neighbor not in visited or len(path) < visited[neighbor]:
                    visited[neighbor] = len(path)
                    stack.append((neighbor, path + [neighbor]))
    return None

def display_board(state):
    for i in range(0, 9, 3):
        print(f"{state[i]} {state[i+1]} {state[i+2]}")
    print()

initial_state = (1, 2, 3, 0, 4, 6, 7, 5, 8)
goal_state = (1, 2, 3, 4, 5, 6, 7, 8, 0)

path = dfs(initial_state, goal_state, max_depth=3)

if path:
    for step, state in enumerate(path):
        print(f"Step {step}:")
        display_board(state)
else:
    print("No solution found within the depth limit.")
