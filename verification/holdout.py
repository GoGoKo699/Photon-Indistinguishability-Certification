"""Exact pass-and-nonsymmetry spectra for the finite cases of the proof.

Run with python3 verification/holdout.py from the repository root.
Uses the local thinning coefficients and character routines in random_blocks.
"""
from fractions import Fraction as Q
from math import comb

from random_blocks import (check, convolution, local, partitions, pass_masses,
                           spectrum)


def holdout(m, t, flags):
    """Twirl two complementary failure effects and subtract their spectra."""
    block = pass_masses(flags)
    test = {(): Q(1)}
    for _ in range(t // 6):
        test = convolution(test, block)
    identity = {(1,) * m: Q(1)}
    symmetric = pass_masses({s: Q(s != (m,)) for s in partitions(m)})
    # (I - P_keep x T_pass) - (I - I_keep x T_pass) = Q_keep x T_pass.
    either = spectrum(m+t, convolution(symmetric, test))
    flagged = spectrum(m+t, convolution(identity, test))
    return {s: either[s] - flagged[s] for s in either}


def compare_twelve(joint, flags, u, q):
    check(len(joint) == 77, "all partitions of 12")
    top = sorted(joint, key=joint.get, reverse=True)[:3]
    check(top == [(11, 1), (10, 1, 1), (10, 2)], "leading sectors")
    check(joint[11, 1] == Q(5, 11) > joint[10, 1, 1], "unique maximum")
    check(joint[10, 1, 1] == (15 + 25*(1-u))/55 == Q(195341, 440000),
          "exterior square")
    check(joint[10, 2] == (14 + 25*(1-u))/54 == Q(62447, 144000),
          "two-row sector")
    # Using only the local minimum gives an upper bound, not the actual risk.
    coarse = holdout(6, 6, {s: q if s != (6,) else Q(0) for s in flags})
    check(all(joint[s] <= coarse[s] for s in joint), "gap comparison")
    check(coarse[10, 2] == (14 + 25*(1-q))/54 > coarse[11, 1] == Q(5, 11),
          "gap alone reverses the two-row ordering")
    print("Checked 77 sectors. Local standard flag", u, "minimum", q)
    for s in top:
        print(s, "pass and nonsymmetric", joint[s], "gap bound", coarse[s])


# One tested block with fewer than six retained photons. Each maximum
# allows arbitrary internal dimension. Two levels already beat the standard.
EXCEPTIONS = {
    2: ((4, 1, 1, 1, 1), Q(7343831, 35000000)),
    3: ((3, 3, 3), Q(6841103, 21000000)),
    4: ((5, 5), Q(8008961, 21000000)),
    5: ((6, 5), Q(17827089, 44000000)),
}
TWO_LEVELS = {
    2: ((4, 4), Q(2106599, 14000000)),
    3: ((5, 4), Q(6041507, 21000000)),
}


def check_case(m, t, flags, u, q):
    n = m + t
    joint = holdout(m, t, flags)
    check(joint[n,] == 0 and all(0 <= x <= 1 for x in joint.values()),
          ("physical probabilities", m, t))
    standard = Q(m-1, n-1)
    check(joint[n-1, 1] == standard, ("standard", m, t))
    # The standard on the tested slots has averaged flag 5tu/[6(t-1)].
    a = comb(m, 2) + (m-1)*(t-1-5*t*u/6)
    b = comb(n-1, 2)
    check(joint[n-2, 2] == (a-1)/(b-1) < joint[n-2, 1, 1] == a/b < standard,
          ("two boxes below first row", m, t))
    shape, value = (n-1, 1), standard
    if t == 6 and m < 6:
        shape, value = EXCEPTIONS[m]
        small, score = TWO_LEVELS.get(m, (shape, value))
        check(max(x for s, x in joint.items() if len(s) <= 2)
              == joint[small] == score > standard, ("two levels", m))
    check(joint[shape] == value > max(x for s, x in joint.items() if s != shape),
          ("unique maximum", m, t))
    print("kept", m, "tested", t, "sectors", len(joint), "max", shape, value)
    if (m, t) == (6, 6):
        compare_twelve(joint, flags, u, q)


def main():
    flags = local(Q(9, 10))
    u = flags[5, 1]
    q = min(x for s, x in flags.items() if s != (6,))
    check(u == Q("0.623295") and q == Q("0.562788"), "local flags")
    for t, last in [(6, 9), (12, 5)]:
        for m in range(2, last + 1):
            check_case(m, t, flags, u, q)


if __name__ == "__main__":
    main()
