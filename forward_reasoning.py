print("Name: BHUVAN A B")
print("USN: 1WN24CS064")
print()

# Forward Reasoning (FOL-FC-Ask) on the "criminal" problem
# Facts are ground; rules are (premises, conclusion) with variables starting with '?'
# Problem: Robert, an American, sold all of country A's missiles to A.
#          A is an enemy of America. Prove that Robert is a criminal.


def is_variable(x):
    return isinstance(x, str) and x.startswith("?")


def unify(x, y, theta):
    """Unify two terms under substitution theta. Returns new theta or None."""
    if theta is None:
        return None
    if x == y:
        return theta
    if is_variable(x):
        if x in theta:
            return unify(theta[x], y, theta)
        return {**theta, x: y}
    if is_variable(y):
        return unify(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y) and x[0] == y[0]:
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None


def substitute(x, theta):
    if is_variable(x):
        return substitute(theta[x], theta) if x in theta else x
    if isinstance(x, tuple):
        return (x[0],) + tuple(substitute(a, theta) for a in x[1:])
    return x


def match_all(premises, known, theta):
    """Yield every substitution that makes all premises match facts in 'known'."""
    if not premises:
        yield theta
        return
    first, rest = premises[0], premises[1:]
    for fact in known:
        t = unify(first, fact, theta)
        if t is not None:
            yield from match_all(rest, known, t)


def fol_fc_ask(facts, rules, query):
    known = set(facts)
    iteration = 0
    while True:
        iteration += 1
        new = set()
        for premises, conclusion in rules:
            for theta in match_all(premises, known, {}):
                derived = substitute(conclusion, theta)
                if derived not in known and derived not in new:
                    new.add(derived)
        print(f"Iteration {iteration}: new facts = {sorted(new, key=str) if new else 'none'}")
        if not new:
            return False
        known |= new
        if query in known:
            return True


def pretty(term):
    return f"{term[0]}({', '.join(str(a) for a in term[1:])})"


if __name__ == "__main__":
    facts = [
        ("American", "Robert"),
        ("Enemy", "A", "America"),
        ("Owns", "A", "T1"),          # from existential instantiation of "A owns some missile"
        ("Missile", "T1"),
    ]

    rules = [
        # Missile(x) AND Owns(A, x)  ->  Sells(Robert, x, A)
        ([("Missile", "?x"), ("Owns", "A", "?x")], ("Sells", "Robert", "?x", "A")),
        # Missile(x)  ->  Weapon(x)
        ([("Missile", "?x")], ("Weapon", "?x")),
        # Enemy(x, America)  ->  Hostile(x)
        ([("Enemy", "?x", "America")], ("Hostile", "?x")),
        # American(p) AND Weapon(q) AND Sells(p, q, r) AND Hostile(r)  ->  Criminal(p)
        ([("American", "?p"), ("Weapon", "?q"), ("Sells", "?p", "?q", "?r"), ("Hostile", "?r")],
         ("Criminal", "?p")),
    ]

    query = ("Criminal", "Robert")

    print("Initial facts:")
    for f in facts:
        print("  ", pretty(f))
    print()

    proved = fol_fc_ask(facts, rules, query)
    print()
    if proved:
        print("Query", pretty(query), "is PROVED by forward reasoning.")
        print("Robert is a criminal.")
    else:
        print("Query could not be proved.")
