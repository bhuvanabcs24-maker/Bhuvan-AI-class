print("Name: BHUVAN A B")
print("USN: 1WN24CS064")
print()

# FIRST-ORDER LOGIC RESOLUTION

# A literal is represented as:
# (sign, predicate, arguments)
# sign = True  -> Positive literal
# sign = False -> Negative literal
#
# Variables start with ?
# Example: ?x, ?y


# ------------------------------------------------
# STEP 1: CONVERT KNOWLEDGE BASE INTO CNF
# ------------------------------------------------

clauses = [

    # 1. John likes all kinds of food
    [(False, "Food", ("?x",)),
     (True, "Likes", ("John", "?x"))],

    # 2. Apple is food
    [(True, "Food", ("Apple",))],

    # 2. Vegetables are food
    [(False, "Vegetable", ("?x",)),
     (True, "Food", ("?x",))],

    # 3. Anyone who eats something and is not killed
    #    implies that it is food
    [(False, "Eats", ("?x", "?y")),
     (True, "Killed", ("?x",)),
     (True, "Food", ("?y",))],

    # 4. Anil eats peanuts
    [(True, "Eats", ("Anil", "Peanuts"))],

    # 4. Anil is alive
    [(True, "Alive", ("Anil",))],

    # 5. Harry eats everything Anil eats
    [(False, "Eats", ("Anil", "?x")),
     (True, "Eats", ("Harry", "?x"))],

    # 6. Anyone alive implies not killed
    [(False, "Alive", ("?x",)),
     (False, "Killed", ("?x",))],

    # 7. Anyone not killed implies alive
    [(True, "Killed", ("?x",)),
     (True, "Alive", ("?x",))]
]


# ------------------------------------------------
# STEP 2: NEGATE THE CONCLUSION
# ------------------------------------------------

# Conclusion: Likes(John, Peanuts)
# Negated conclusion: NOT Likes(John, Peanuts)

negated_goal = [
    (False, "Likes", ("John", "Peanuts"))
]

clauses.append(negated_goal)

print("STEP 1: CNF clauses created.")
print("STEP 2: Negated conclusion added.")
print("\nStarting resolution...\n")


# ------------------------------------------------
# HELPER FUNCTIONS
# ------------------------------------------------

counter = 0


def is_variable(x):
    return isinstance(x, str) and x.startswith("?")


def apply_substitution(term, subst):
    while is_variable(term) and term in subst:
        term = subst[term]
    return term


def substitute_literal(literal, subst):
    sign, pred, args = literal
    return (sign, pred,
            tuple(apply_substitution(a, subst) for a in args))


def unify_terms(a, b, subst):

    a = apply_substitution(a, subst)
    b = apply_substitution(b, subst)

    if a == b:
        return subst

    if is_variable(a):
        subst[a] = b
        return subst

    if is_variable(b):
        subst[b] = a
        return subst

    return None


def unify_literals(l1, l2):

    sign1, pred1, args1 = l1
    sign2, pred2, args2 = l2

    if sign1 == sign2 or pred1 != pred2:
        return None

    if len(args1) != len(args2):
        return None

    subst = {}

    for a, b in zip(args1, args2):
        subst = unify_terms(a, b, subst)

        if subst is None:
            return None

    return subst


def standardize(clause):

    global counter
    counter += 1

    mapping = {}

    new_clause = []

    for sign, pred, args in clause:

        new_args = []

        for arg in args:

            if is_variable(arg):

                if arg not in mapping:
                    mapping[arg] = arg + "_" + str(counter)

                new_args.append(mapping[arg])

            else:
                new_args.append(arg)

        new_clause.append((sign, pred, tuple(new_args)))

    return new_clause


def resolve(c1, c2):

    c1 = standardize(c1)
    c2 = standardize(c2)

    resolvents = []

    for i, l1 in enumerate(c1):

        for j, l2 in enumerate(c2):

            subst = unify_literals(l1, l2)

            if subst is not None:

                remaining = (
                    c1[:i] + c1[i+1:] +
                    c2[:j] + c2[j+1:]
                )

                new_clause = [
                    substitute_literal(lit, subst)
                    for lit in remaining
                ]

                # Remove duplicate literals
                new_clause = list(dict.fromkeys(new_clause))

                # Remove tautological clauses
                tautology = False

                for lit in new_clause:
                    opposite = (not lit[0], lit[1], lit[2])

                    if opposite in new_clause:
                        tautology = True
                        break

                if not tautology:
                    resolvents.append(new_clause)

    return resolvents


# ------------------------------------------------
# STEP 3: RESOLUTION ALGORITHM
# ------------------------------------------------

def resolution(clauses):

    # Negated goal is the initial set of support
    support = [clauses[-1]]

    # Other clauses are the knowledge base
    usable = clauses[:-1]

    step = 1

    seen = set()

    def clause_key(clause):
        # Canonicalize variable names for duplicate detection
        ordered = sorted(clause, key=lambda x: (x[1], x[0], x[2]))
        mapping = {}
        result = []

        for sign, pred, args in ordered:
            new_args = []

            for arg in args:
                if is_variable(arg):
                    if arg not in mapping:
                        mapping[arg] = "?v" + str(len(mapping))
                    new_args.append(mapping[arg])
                else:
                    new_args.append(arg)

            result.append((sign, pred, tuple(new_args)))

        return tuple(result)

    for clause in usable + support:
        seen.add(clause_key(clause))

    # ------------------------------------------------
    # STEP 4: REPEATEDLY RESOLVE CLAUSES
    # ------------------------------------------------

    while support:

        new_support = []

        for s_clause in support:

            for k_clause in usable:

                resolvents = resolve(s_clause, k_clause)

                for resolvent in resolvents:

                    key = clause_key(resolvent)

                    if key in seen:
                        continue

                    seen.add(key)

                    print("Step", step, ":", resolvent)
                    step += 1

                    # Empty clause means contradiction
                    if len(resolvent) == 0:

                        print("\nEmpty clause (□) derived!")
                        print("Contradiction found.")
                        print("\nCONCLUSION PROVED:")
                        print("John likes peanuts.")
                        return True

                    new_support.append(resolvent)

        # Also resolve clauses within the set of support
        for i in range(len(support)):

            for j in range(i + 1, len(support)):

                resolvents = resolve(support[i], support[j])

                for resolvent in resolvents:

                    key = clause_key(resolvent)

                    if key not in seen:

                        seen.add(key)

                        if len(resolvent) == 0:
                            print("\nEmpty clause (□) derived!")
                            print("CONCLUSION PROVED!")
                            return True

                        new_support.append(resolvent)

        support = new_support

    print("No contradiction found.")
    print("Conclusion could not be proved.")
    return False


# ------------------------------------------------
# EXECUTION
# ------------------------------------------------

result = resolution(clauses)
