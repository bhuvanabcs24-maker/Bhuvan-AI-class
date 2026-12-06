from itertools import product

print("Name: BHUVAN A B")
print("USN: 1WN24CS064")
print()

# Propositional logic: Truth-table entailment check
# KB    = (Q -> P) AND (P -> NOT Q) AND (Q OR R)
# Query = R, then R -> P, then Q -> R

SYMBOLS = ["P", "Q", "R"]


def implies(a, b):
    return (not a) or b


def kb(m):
    return (implies(m["Q"], m["P"])
            and implies(m["P"], not m["Q"])
            and (m["Q"] or m["R"]))


def tt_entails(kb_fn, query_fn):
    models = []
    for values in product([True, False], repeat=len(SYMBOLS)):
        m = dict(zip(SYMBOLS, values))
        if kb_fn(m):
            models.append(m)
            if not query_fn(m):
                return False, models
    return True, models


def tv(b):
    return "T" if b else "F"


def print_truth_table():
    print("Truth table (P Q R | KB | R->P | Q->R)")
    for values in product([True, False], repeat=len(SYMBOLS)):
        m = dict(zip(SYMBOLS, values))
        print(f"{tv(m['P'])} {tv(m['Q'])} {tv(m['R'])} |  {tv(kb(m))} |   {tv(implies(m['R'], m['P']))}   |  {tv(implies(m['Q'], m['R']))}")
    print()


if __name__ == "__main__":
    print_truth_table()

    _, models = tt_entails(kb, lambda m: True)
    print("Models of KB:")
    for m in models:
        print(f"  P={tv(m['P'])}, Q={tv(m['Q'])}, R={tv(m['R'])}")
    print()

    queries = [
        ("R", lambda m: m["R"]),
        ("R -> P", lambda m: implies(m["R"], m["P"])),
        ("Q -> R", lambda m: implies(m["Q"], m["R"])),
    ]
    for text, q in queries:
        entailed, _ = tt_entails(kb, q)
        print(f"KB entails {text}?  {'YES' if entailed else 'NO'}")
