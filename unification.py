print("Name: BHUVAN A B")
print("USN: 1WN24CS064")
print()

# Unification in First-Order Logic
# A term is a string (constant, or variable if it starts with '?')
# or a tuple (predicate, arg1, arg2, ...) for a compound expression.


def is_variable(x):
    return isinstance(x, str) and x.startswith("?")


def is_compound(x):
    return isinstance(x, tuple)


def substitute(x, theta):
    if is_variable(x):
        return substitute(theta[x], theta) if x in theta else x
    if is_compound(x):
        return (x[0],) + tuple(substitute(a, theta) for a in x[1:])
    return x


def occurs(var, x, theta):
    x = substitute(x, theta)
    if x == var:
        return True
    if is_compound(x):
        return any(occurs(var, a, theta) for a in x[1:])
    return False


def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    if is_variable(x) and x in theta:
        return unify(var, theta[x], theta)
    if occurs(var, x, theta):
        return None                      # occurs check fails
    new = dict(theta)
    new[var] = x
    return new


def unify(x, y, theta=None):
    if theta is None:
        theta = {}
    if x == y:
        return theta
    if is_variable(x):
        return unify_var(x, y, theta)
    if is_variable(y):
        return unify_var(y, x, theta)
    if is_compound(x) and is_compound(y):
        if x[0] != y[0] or len(x) != len(y):   # different predicate or arity
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None                          # two different constants


def show(theta):
    if theta is None:
        return "FAILURE"
    if not theta:
        return "{}"
    return "{" + ", ".join(f"{k}/{substitute(v, theta)}" for k, v in theta.items()) + "}"


if __name__ == "__main__":
    # Example 1: unifiable
    expr1 = ("knows", "John", "?x")
    expr2 = ("knows", "?y", "Jane")
    mgu = unify(expr1, expr2)
    print("Expr 1 :", expr1)
    print("Expr 2 :", expr2)
    print("MGU    :", show(mgu))
    print("Result :", substitute(expr1, mgu))
    print()

    # Example 2: not unifiable (same variable bound to two different constants)
    expr3 = ("P", "?x", "?x")
    expr4 = ("P", "John", "Mary")
    mgu2 = unify(expr3, expr4)
    print("Expr 1 :", expr3)
    print("Expr 2 :", expr4)
    print("MGU    :", show(mgu2))
