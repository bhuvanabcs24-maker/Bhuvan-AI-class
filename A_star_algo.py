print("Name: BHUVAN A B")
print("USN: 1WN24CS064")
print()

import heapq

# Global goal definition
GOAL = (1, 2, 3, 8, 0, 4, 7, 6, 5)
# Precompute goal positions for Manhattan distance: {value: (row, col)}
GOAL_POS = {val: divmod(i, 3) for i, val in enumerate(GOAL)}

def get_moves(state):
    idx = state.index(0)
    r, c = divmod(idx, 3)
    moves = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        if 0 <= r + dr < 3 and 0 <= c + dc < 3:
            n_idx = (r + dr) * 3 + (c + dc)
            s = list(state)
            s[idx], s[n_idx] = s[n_idx], s[idx]
            moves.append(tuple(s))
    return moves

def manhattan(state):
    dist = 0
    for i, val in enumerate(state):
        if val != 0:
            t_r, t_c = GOAL_POS[val]
            r, c = divmod(i, 3)
            dist += abs(t_r - r) + abs(t_c - c)
    return dist

def is_solvable(state):
    def count_inversions(s):
        flat = [x for x in s if x != 0]
        return sum(flat[i] > flat[j] for i in range(len(flat)) for j in range(i + 1, len(flat)))
    # A state is solvable if its inversion parity matches the goal's inversion parity
    return count_inversions(state) % 2 == count_inversions(GOAL) % 2

def solve_8_puzzle(start):
    if not is_solvable(start):
        return None
    queue = [(manhattan(start), 0, start, [])]
    visited = {start: 0}
    
    while queue:
        _, g, curr, path = heapq.heappop(queue)
        if curr == GOAL: 
            return path + [curr]
        for nxt in get_moves(curr):
            if nxt not in visited or g + 1 < visited[nxt]:
                visited[nxt] = g + 1
                heapq.heappush(queue, (g + 1 + manhattan(nxt), g + 1, nxt, path + [curr]))
    return None

def print_board(state):
    for i in range(0, 9, 3):
        print(" ".join(map(str, state[i:i+3])))
    print("-----")

if __name__ == "__main__":
    print("Enter the 9 numbers (0-8). You can type them all on one line separated by spaces,")
    print("or press Enter after each row/number:")
    
    inputs = []
    while len(inputs) < 9:
        try:
            line = input().strip()
            if line:
                inputs.extend(map(int, line.split()))
        except (ValueError, IndexError):
            print("Invalid character detected. Re-enter valid numbers.")
            inputs = []
            break
            
    start_state = tuple(inputs[:9])
    
    if len(start_state) != 9 or set(start_state) != set(range(9)):
        print("Invalid input sequence. Must be exactly 9 unique digits from 0 to 8.")
    else:
        solution = solve_8_puzzle(start_state)
        if solution:
            print(f"\nSolved in {len(solution) - 1} steps:\n")
            for step in solution:
                print_board(step)
        else:
            print("This initial state is mathematically unsolvable for your goal state.")
