"""Exact wiring checks using only the Python standard library.

Input: local thinning coefficients from the six-port spectrum calculation.
Output: class-algebra spectra on all shapes through 18 slots, crossover
brackets and checks on the rational identities in the induction.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial


# Columns multiply eta^4(1-eta)^2, eta^5(1-eta), eta^6 respectively.
ROWS = {
    (6,): (0, 0, 0),
    (5, 1): (Q(4, 5), Q(22, 15), 1),
    (4, 2): (Q(10, 9), Q(50, 27), Q(68, 81)),
    (4, 1, 1): (Q(7, 5), Q(32, 15), Q(13, 15)),
    (3, 3): (Q(6, 5), Q(28, 15), Q(13, 15)),
    (3, 2, 1): (Q(3, 2), Q(7, 3), Q(11, 12)),
    (3, 1, 1, 1): (Q(11, 5), 3, Q(9, 10)),
    (2, 2, 2): (Q(8, 5), Q(14, 5), Q(4, 5)),
    (2, 2, 1, 1): (Q(20, 9), Q(10, 3), Q(26, 27)),
    (2, 1, 1, 1, 1): (Q(18, 5), Q(22, 5), 1),
    (1,) * 6: (6, 6, 1),
}


def check(ok, label):
    if not ok:
        raise AssertionError(label)


def partitions(n, bound=None):
    if n == 0:
        yield ()
        return
    for j in range(min(n, bound or n), 0, -1):
        for tail in partitions(n - j, j):
            yield (j,) + tail


@lru_cache(None)
def character(shape, cycles):
    """Murnaghan-Nakayama via bead moves. A crossed bead changes the sign."""
    if not cycles:
        return int(not shape)
    length = len(shape)
    beads = [x + length - 1 - i for i, x in enumerate(shape)]
    total = 0
    for i, old in enumerate(beads):
        new = old - cycles[0]
        if new < 0 or new in beads:
            continue
        height = sum(new < x < old for x in beads)
        moved = sorted(beads[:i] + [new] + beads[i + 1:], reverse=True)
        reduced = tuple(x + j + 1 - length for j, x in enumerate(moved))
        total += (-1)**height * character(tuple(filter(None, reduced)), cycles[1:])
    return total


def dim(shape):
    return character(shape, (1,) * sum(shape))


def pass_masses(flags):
    """Total coefficient of each class in the central one-block pass effect.

    A primitive central idempotent has individual coefficient d*chi/n!.
    A class of type mu has n!/z_mu elements.
    """
    result = {}
    for cycles in flags:
        z = 1
        for k, multiplicity in Counter(cycles).items():
            z *= k**multiplicity * factorial(multiplicity)
        result[cycles] = sum(Q(dim(shape) * character(shape, cycles), z)
                             * (1 - flag) for shape, flag in flags.items())
    check(sum(result.values()) == 1, "symmetric state must pass")
    return result


def convolution(one, two):
    """Disjoint supports concatenate cycle types before the global twirl."""
    result = defaultdict(Q)
    for left, x in one.items():
        for right, y in two.items():
            result[tuple(sorted(left + right, reverse=True))] += x * y
    return result


def spectrum(n, masses):
    shapes = tuple(partitions(n))
    check(sum(dim(s)**2 for s in shapes) == factorial(n), ("dimensions", n))
    result = {}
    for shape in shapes:
        passed = sum(c * character(shape, t) for t, c in masses.items())
        result[shape] = 1 - passed / dim(shape)
    check(result[(n,)] == 0 and all(0 <= x <= 1 for x in result.values()),
          ("physical probabilities", n))
    return result


def local(eta):
    return {shape: eta**4 * (a*(1-eta)**2 + b*eta*(1-eta) + c*eta**2)
            for shape, (a, b, c) in ROWS.items()}


def check_wiring(name, flags):
    size = max(max(t) for t in flags)
    block = pass_masses(flags)
    masses = {(): Q(1)}
    for n in range(size, 19, size):
        masses = convolution(masses, block)
        actual = spectrum(n, masses)
        if n == size:
            check(actual == flags, ("one-block inversion", name))
        del actual[(n,)]
        value = min(actual.values())
        minimizers = [s for s in actual if actual[s] == value]
        expected = flags[(size-1, 1)] * Q((size-1)*n, size*(n-1))
        check(actual[(n-1, 1)] == expected, ("standard", name, n))
        if n >= 2*size and n >= 6:
            check(minimizers == [(n-1, 1)], ("sharpness", name, n))
        if name == "Fourier" and n == 6:
            check(minimizers == [(4, 2)] and value == Q("0.562788"),
                  "six-port floor")
        if n % 6 == 0:
            print(name, n, "minimum", value, "on", minimizers)


def check_bracket(f, lower, upper):
    check(f(Q(lower)) < 0 < f(Q(upper)), ("root bracket", lower, upper))


def identities():
    check(set(ROWS) == set(partitions(6)), "all six-box shapes")
    for shape, row in ROWS.items():
        if shape != (6,):
            check(all(x >= Q(4, 5)*y for x, y in zip(row, ROWS[(5, 1)])),
                  ("scaled comparison", shape))
        if shape not in {(6,), (5, 1), (2, 2, 2)}:
            check(all(x >= y for x, y in zip(row, ROWS[(4, 2)])),
                  ("local envelope", shape))
    # Each scaled row difference is quadratic. Three points determine it.
    for t in (Q(1, 4), Q(1, 2), Q(1)):
        p = local(t)
        check(405*(p[(5, 1)] - p[(4, 2)])/t**4 == 95*t**2 + 96*t - 126,
              "first sector switch")
        check(405*(p[(4, 2)] - p[(2, 2, 2)])/t**4 == 2*(101*t**2 + 6*t - 99),
              "second sector switch")
    check_bracket(lambda t: 95*t**2 + 96*t - 126, ".75235", ".75236")
    check_bracket(lambda t: 101*t**2 + 6*t - 99, ".96079", ".96080")
    check_bracket(lambda t: 5*local(t)[(5, 1)] - 3*t**2,
                  ".81142702328", ".81142702329")
    check_bracket(lambda t: 5*local(t)[(4, 2)] - 3*t**2,
                  ".82958310617", ".82958310618")
    b = Q(4, 5)
    r = Q(20, 154)
    check(2*b*(1-r) - b**2*(1-2*r+Q(1, 132)) == Q(10, 11) + Q(26, 5775),
          "twelve-slot bound")
    check(min((35+18*b)/54, (35+20*b)/55) > Q(10, 11), "two boxes below top")
    # After clearing the denominators the numerator has degree at most four.
    for x in range(5):
        n = x + 18
        a = Q(5*(n-6), 6*(n-7))
        v = Q(2, n*(n-3))
        rest = 15*v
        first = Q((n-6)*(n-7), n*(n-3))
        floor = a*(1-(1-b)*rest-b*v) + b*(1-a)*(1-first)
        excess = floor - Q(5*n, 6*(n-1))
        check(excess * 15*n*(n-7)*(n-3)*(n-1)
              == 2*(10*x**3+358*x**2+4054*x+14511), "induction identity")
    print("Coefficient bounds, switch points and induction identities verified")


def main():
    identities()
    eta = Q(9, 10)
    flags = local(eta)
    check(flags[(5, 1)] == Q("0.623295"), "tag contrast")
    check(flags[(5, 1)] * Q(5, 6) == Q("0.5194125"), "tag probability")
    check(eta**6 * ROWS[(4, 2)][2] == Q("0.446148") < Q("0.486"),
          "dropping partial counts loses to pairs")
    s, q = Q("0.5194125"), Q("0.562788")
    check((1-s)*q*(10*12-42) > s*(12+28) and 10*(1-s)*q > s,
          "90 percent induction intercept and slope")
    check_wiring("Pairs", {(2,): Q(0), (1, 1): eta**2})
    check_wiring("Fourier", flags)
    comparison = {s: Q(4, 5) for s in ROWS}
    comparison[(6,)] = Q(0)
    comparison[(5, 1)] = Q(1)
    check_wiring("Comparison B", comparison)


if __name__ == "__main__":
    main()
