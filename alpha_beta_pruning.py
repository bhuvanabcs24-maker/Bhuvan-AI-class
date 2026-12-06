import math


def alpha_beta_search(values, depth, branching_factor):
    stats = {"evaluated_leaves": 0, "cutoffs": 0}

    def max_value(node_idx, current_depth, alpha, beta):
        if current_depth == depth:
            stats["evaluated_leaves"] += 1
            return values[node_idx]

        v = -math.inf
        for i in range(branching_factor):
            child_idx = node_idx * branching_factor + i
            v = max(v, min_value(child_idx, current_depth + 1, alpha, beta))
            if v >= beta:
                stats["cutoffs"] += 1
                return v
            alpha = max(alpha, v)
        return v

    def min_value(node_idx, current_depth, alpha, beta):
        if current_depth == depth:
            stats["evaluated_leaves"] += 1
            return values[node_idx]

        v = math.inf
        for i in range(branching_factor):
            child_idx = node_idx * branching_factor + i
            v = min(v, max_value(child_idx, current_depth + 1, alpha, beta))
            if v <= alpha:
                stats["cutoffs"] += 1
                return v
            beta = min(beta, v)
        return v

    if depth == 0:
        return None, values[0], {"evaluated_leaves": 1, "pruned_leaves": 0, "cutoffs": 0}

    best_value = -math.inf
    best_branch = -1
    alpha = -math.inf
    beta = math.inf

    # Root MAX node: evaluates each top-level action and tracks the optimal branch
    for i in range(branching_factor):
        val = min_value(node_idx=i, current_depth=1, alpha=alpha, beta=beta)
        if val > best_value:
            best_value = val
            best_branch = i + 1
        alpha = max(alpha, best_value)

    total_leaves = branching_factor ** depth
    stats["pruned_leaves"] = total_leaves - stats["evaluated_leaves"]
    return best_branch, best_value, stats


if __name__ == "__main__":
    print("Name: BHUVAN A B")
    print("USN: 1WN24CS064")
    print()
    depth = int(input("Enter tree depth (number of levels below root): "))
    branching_factor = int(input("Enter branching factor (children per node): "))

    total_leaves = branching_factor ** depth
    raw = input(f"Enter {total_leaves} space-separated leaf values: ").split()
    values = [int(x) for x in raw]

    if len(values) != total_leaves:
        raise ValueError(f"Expected {total_leaves} values, but got {len(values)}.")

    best_branch, optimal_value, stats = alpha_beta_search(values, depth, branching_factor)

    print("\n--- Alpha-Beta Pruning Stats ---")
    print(f"Optimal Action   : Branch {best_branch}")
    print(f"Optimal Value    : {optimal_value}")
    print(f"Leaves Evaluated : {stats['evaluated_leaves']} / {total_leaves}")
    print(f"Leaves Pruned    : {stats['pruned_leaves']} ({stats['cutoffs']} cutoff(s))")