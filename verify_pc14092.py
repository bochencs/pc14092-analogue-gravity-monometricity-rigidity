"""Exact finite checks for the acoustic cone theorem. No external packages."""
from fractions import Fraction as Q
from itertools import product
from math import lcm
from random import Random


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def mat(n, f):
    return [[f(i, j) for j in range(n)] for i in range(n)]


def diag(v):
    return mat(len(v), lambda i, j: v[i] if i == j else 0)


def block(a, b, c, d):
    return [x + y for x, y in zip(a, b)] + [x + y for x, y in zip(c, d)]


def minus(a, b):
    return mat(len(a), lambda i, j: a[i][j] - b[i][j])


def mul(a, b):
    return [[sum(x * y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def det(a):
    """Clear denominators by row, then use exact fraction-free elimination."""
    n = len(a)
    scale = 1
    t = []
    for row in a:
        m = lcm(*(x.denominator for x in row))
        scale *= m
        t.append([x.numerator * (m // x.denominator) for x in row])
    last = 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if t[i][k]), None)
        if pivot is None:
            return Q(0)
        if pivot != k:
            t[pivot], t[k] = t[k], t[pivot]
            scale = -scale
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                p = t[k][k] * t[i][j] - t[i][k] * t[k][j]
                t[i][j], residue = divmod(p, last)
                check(residue == 0, "non-exact fraction-free division")
        last = t[k][k]
    return Q(t[-1][-1], scale)


def directional(h, d, velocity, *, require_positive=True):
    """Test determinant identities at enough frequencies for a polynomial identity."""
    n = len(h)
    r = range(n)
    check(n >= 2 and all(t > 0 for t in d) and det(h), "domain")
    check(all(h[i][j] == h[j][i] for i in r for j in r), "asymmetry")
    if require_positive:
        check(all(h[i][i] > 0 for i in r), "nonpositive diagonal")
    center = Q(sum(velocity), n)
    v = [x - center for x in velocity]
    # HD is diagonally similar to S. Conjugating both blocks avoids square roots.
    hd = mat(n, lambda i, j: h[i][j] * d[j])
    a = Q(sum(v[i] ** 2 + hd[i][i] for i in r), n)
    k = block(diag(v), diag([1] * n), hd, diag(v))
    error = minus(mul(k, k), diag([a] * (2 * n)))
    lhs = sum(error[i][j] * error[j][i] for i in range(2*n) for j in range(2*n))
    rhs = 2 * sum((v[i] ** 2 + hd[i][i] - a) ** 2 for i in r)
    rhs += 2 * sum(h[i][j] ** 2 * d[i] * d[j] for i in r for j in r if i != j)
    rhs += 8 * sum(v[i] ** 2 * hd[i][i] for i in r)
    check(lhs == rhs, "trace identity")
    # The first two traces force the unique candidate center and a.
    power = True
    for x in sorted(set(range(-n, n+1)).union(v)):
        t = diag([x - y for y in v])
        f = (-1) ** n * det(block(h, t, t, diag(d)))
        via_pencil = det(minus(mul(t, t), hd))
        via_companion = det(minus(diag([x] * (2 * n)), k))
        check(f == via_pencil == via_companion, "Schur or companion determinant")
        power = power and f == (x*x - a) ** n
    rigid = not any(v) and hd == diag([a] * n)
    if require_positive:
        check(power == rigid == (lhs == 0), "directional rigidity")
    return power, rigid, a


def small_grid():
    count = 0
    for x, y, z, u, w in product(range(1, 4), range(1, 4), range(-2, 3),
                                 range(-1, 2), range(-1, 2)):
        if x*y != z*z:
            directional([[x, z], [z, y]], [1, 2], [u, w])
            count += 1
    return count


def stress(rng):
    count = 0
    for n in range(2, 10):
        for _ in range(5):
            b = mat(n, lambda i, j: rng.randrange(-3, 4))
            gram = mul(b, list(zip(*b)))
            h = mat(n, lambda i, j: gram[i][j] + int(i == j))
            d = [Q(rng.randrange(1, 8), rng.randrange(1, 6)) for _ in range(n)]
            u = [Q(rng.randrange(-6, 7), rng.randrange(1, 4)) for _ in range(n)]
            directional(h, d, u)
            tuned = diag([Q(7, 3)/x for x in d])
            shared = [u[0]] * n
            check(directional(tuned, d, shared)[0], "tuned case")
            u1 = shared[:]
            u1[-1] += Q(1, 10**7)
            check(not directional(tuned, d, u1)[0], "small counterflow undetected")
            tuned[0][-1] = tuned[-1][0] = Q(1, 10**7)
            check(not directional(tuned, d, shared)[0], "mixing undetected")
            count += 4
    return count


def controls():
    # Equal on each coordinate axis, different in their sum direction.
    def same(x, y):
        return directional(diag([1, 1]), [x*x+y*y, x*x+y*y+x*y], [0, 0])[0]

    check(same(1, 0) and same(0, 1) and not same(1, 1), "anisotropy")
    # An indefinite counterexample outside the sign hypothesis.
    bad = [[Q(-1, 4), 1], [1, Q(-1, 4)]]
    check(directional(bad, [1, 1], [1, -1], require_positive=False)
          == (True, False, Q(3, 4)), "sign counterexample")
    # Tuned inequivalent branches, then radially varying both densities.
    for lam in (Q(1, 4), Q(1, 9), Q(4, 11)):
        p = [[1, -1], [-1, 1]]
        h = diag([2, 1])
        w = mat(2, lambda i, j: lam*p[i][j]/2)
        g = minus(h, w)
        b = [lam-sum(row) for row in g]
        check(all(b[i]+sum(g[i])-lam == 0 for i in range(2)), "rest equilibrium")
        check(directional(h, [1, 2], [0, 0])[0], "unequal branches")
        for k in range(4):
            m = mul(h, mat(2, lambda i, j: 2*lam*p[i][j] + (i+1)*k*k*(i == j)))
            for y in range(-1, 4):
                check(det(minus(diag([y, y]), m)) ==
                      (y - 2*k*k)*(y - 2*k*k - 6*lam), "gap")
        rho = 1 + Q(1, 10**6)
        moved = mat(2, lambda i, j: g[i][j] + w[i][j]/rho)
        check(not directional(moved, [rho, 2*rho], [0, 0])[0], "radial perturbation")


def trees(rng):
    # A random parent of lower index gives a rooted spanning tree.
    for n in range(2, 52):
        root_densities = [rng.randrange(1, 10) for _ in range(n)]
        parent = [0] + [rng.randrange(i) for i in range(1, n)]
        target = [rng.randrange(-8, 9) for _ in range(n)]
        target[0] -= sum(target)
        residual, realized = target[:], [0]*n
        for i in reversed(range(1, n)):
            j = parent[i]
            weight = 2*root_densities[i]*root_densities[j]
            y = Q(residual[i], weight)
            residual[j] += weight*y
            realized[i] += weight*y
            realized[j] -= weight*y
        check(realized == target and residual[0] == 0, "tree flow")


def main():
    rng = Random(14092)
    grid, random_count = small_grid(), stress(rng)
    controls()
    trees(rng)
    print(f"PASS: {grid} grid cases, {random_count} stress cases (N=2..9),"
          " 50 tree flows, anisotropy, sign, gap and density controls.")


if __name__ == "__main__":
    main()
