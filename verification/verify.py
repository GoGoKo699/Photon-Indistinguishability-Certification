"""Finite regression checks for photon indistinguishability certification."""

import math
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations, product

import numpy as np
from scipy.sparse import eye
from scipy.sparse.linalg import eigsh


def require(condition, description):
    if not condition:
        raise AssertionError(description)


def detector_rates():
    """Remove a common exp(-2d) so every test below uses exact rationals."""
    for i, j in product(range(11), repeat=2):
        eta, d = Q(i, 10), Q(j, 100)
        q = 1 - eta

        def count(s, k):
            # s photons present, k registered. The rest of k comes from noise.
            return sum(math.comb(s, r) * eta**r * q**(s-r)
                       * d**(k-r) / math.factorial(k-r)
                       for r in range(min(s, k) + 1))

        bunch_11 = count(2, 1) * count(0, 1)
        split_11 = count(1, 1)**2
        control_20_or_02 = 2 * count(1, 2) * count(1, 0)
        require(bunch_11 == control_20_or_02 == 2*eta*q*d + q*q*d*d,
                f"reference mismatch at {eta=}, {d=}")
        require(split_11 - bunch_11 == eta**2, "wrong pair contrast")
    print("Detector law and identity control agree on 121 rational grid points")


def score_checks():
    """Enumerate complete bit records of four independent test/reference pairs."""
    m = 4
    for b in (Q(0), Q(1, 100), Q(1, 5)):
        mass = defaultdict(Q)
        for bits in product((0, 1), repeat=2*m):
            y, r = bits[:m], bits[m:]
            s = sum(y) - sum(r)
            v = sum(a != c for a, c in zip(y, r))
            k = sum(bits)
            mass[v, s] += b**k * (1-b)**(2*m-k)
            # Turning any test zero into a one is a possible signal increment.
            for j, a in enumerate(y):
                if a == 0:
                    alt = y[:j] + (1,) + y[j+1:]
                    sa = sum(alt) - sum(r)
                    va = sum(x != z for x, z in zip(alt, r))
                    require(sa == s + 1 and abs(va-v) == 1, "signal coupling")
        require(sum(mass.values()) == 1, "score normalization")
        require(sum(v*p for (v, s), p in mass.items()) == 2*m*b*(1-b),
                "wrong expected discrepancy count")
        for v in range(m + 1):
            pv = sum(p for (u, s), p in mass.items() if u == v)
            for k in range(v + 1):
                require(mass[v, 2*k-v] == pv * Q(math.comb(v, k), 2**v),
                        "conditional signs are biased")
    print("Paired score has the fair-sign law at each discrepancy count")


def output_pmf(u, inputs):
    """Apply each same-color creation operator in the normalized Fock basis."""
    amplitudes = {(0,) * len(u): 1.0}
    for i in inputs:
        following = defaultdict(complex)
        for state, amp in amplitudes.items():
            for j, n in enumerate(state):
                new = state[:j] + (n+1,) + state[j+1:]
                following[new] += amp * u[j, i] * math.sqrt(n+1)
        amplitudes = following
    weights = np.array([abs(a)**2 for a in amplitudes.values()])
    require(abs(weights.sum()-1) < 1e-12, "optical state normalization")
    return np.array(list(amplitudes)), weights


def five_modes():
    """Columns of four physical inputs, with the vacuum column left out."""
    a = np.random.default_rng(17).normal(size=(5, 5, 2))
    return np.linalg.qr(a[:, :, 0] + 1j*a[:, :, 1])[0][:, :4]


def shared_label_law(u, available, t):
    """Mix number distributions over every subset of the available inputs."""
    law = defaultdict(float)
    for bit in product((0, 1), repeat=len(available)):
        active = tuple(i for i, b in zip(available, bit) if b)
        weight = t**len(active) * (1-t)**(len(available)-len(active))
        occupations, probs = output_pmf(u, active)
        for state, p in zip(occupations, probs):
            if p > 0:
                law[tuple(state)] += weight * p
    require(abs(sum(law.values())-1) < 1e-12, "shared-label law")
    return dict(law)


def successor(k, j):
    return k[:j] + (k[j]+1,) + k[j+1:]


def ratios(law, j):
    return {k: (k[j]+1) * law.get(successor(k, j), 0) / p
            for k, p in law.items()}


def moment_checks():
    """Test the common-label bound with all possible available input sets."""
    u = five_modes()
    count, max_slack = 0, 0
    for bit in product((0, 1), repeat=4):
        available = tuple(i for i, b in enumerate(bit) if b)
        for t in (0.05, 0.25, 0.7):
            law = shared_label_law(u, available, t)
            for j in range(len(u)):
                row_weight = sum(abs(u[j, i])**2 for i in available)
                r = ratios(law, j)
                first = sum(p*r[k] for k, p in law.items())
                second = sum(p*r[k]**2 for k, p in law.items())
                bound = (t*row_weight)**2 / (1-t)
                require(abs(first - t*row_weight) < 1e-12, "first moment")
                require(second <= bound + 1e-12, "second moment")
                if len(available) == 1:
                    require(abs(second - bound) < 1e-12, "one-input equality")
                max_slack = max(max_slack, bound-second)
                count += 1
    require(max_slack > 1e-3, "no strict second-moment example")
    print(f"Shared-label moments  {count} cases  max slack {max_slack:.6f}")

    # Exactly two occupied ports bunch. A missing multiplicity loses the
    # probability of (2,0) from the first moment at the first output.
    splitter = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
    law = shared_label_law(splitter, (0, 1), 0.25)
    wrong = sum(law.get(successor(k, 0), 0) for k in law)
    right = sum(law[k]*h for k, h in ratios(law, 0).items())
    require(abs(right-0.25) < 1e-12 and abs(right-wrong-1/32) < 1e-12,
            "missing multiplicity was not detected")
    poisson_checks(law, 0.07)


def poisson_checks(law, d):
    """Convolve the two-mode law with independent Poisson backgrounds."""
    def noise(k):
        return math.prod(math.exp(-d)*d**a/math.factorial(a) if a >= 0 else 0
                         for a in k)

    def joint(y):
        return {k: p * noise((y[0]-k[0], y[1]-k[1])) for k, p in law.items()}

    r = [ratios(law, j) for j in range(2)]
    entropy, total = 0, 0
    for y in product(range(13), repeat=2):
        weights = joint(y)
        p, q = sum(weights.values()), noise(y)
        total += p
        # Sum nonnegative contributions to relative entropy inside the box.
        entropy += p*math.log(p/q) - p + q
        for j in range(2):
            direct = (y[j]+1) * sum(joint(successor(y, j)).values()) / p
            cond = sum(w*r[j][k] for k, w in weights.items()) / p
            require(abs(direct-d-cond) < 1e-12, "conditional Poisson identity")
    envelope = sum(law[k] * ((d+h)*math.log1p(h/d) - h)
                   for row in r for k, h in row.items())
    quadratic = sum(law[k]*h*h for row in r for k, h in row.items())/(2*d)
    require(abs(total-1) < 1e-12, "large omitted probability")
    require(0 < entropy <= envelope <= quadratic, "Poisson entropy comparison")
    print(f"Poisson entropy in box {entropy:.6f}  "
          f"envelope {envelope:.6f}  quadratic {quadratic:.6f}")


def distinct_label_pgfs():
    """Boundary case where changed labels can be routed independently."""
    m = 4
    u = five_modes()
    w = abs(u)**2
    residual = 1 - w.sum(axis=1)
    require(residual.min() >= -1e-12 and abs(residual.sum()-1) < 1e-12,
            "vacuum output weights")
    z = np.random.default_rng(9).uniform(0, 1, size=(50, m+1))
    subsets = [tuple(i for i in range(m) if bit[i])
               for bit in product((0, 1), repeat=m)]
    pmf = {s: output_pmf(u, s) for s in subsets}

    def fock_pgf(s, args):
        occupations, weights = pmf[s]
        return np.exp(np.log(args) @ occupations.T) @ weights

    def gram_pgf(s):
        # Independent check of the same-color law via a tiny permanent.
        if not s:
            return np.ones(len(z))
        cols = u[:, s]
        gram = np.einsum("ji,bj,jk->bik", cols.conj(), z, cols)
        rows = np.arange(len(s))
        return sum(gram[:, rows, order].prod(axis=1)
                   for order in permutations(rows))

    interference = {s: gram_pgf(s) for s in subsets}
    routed = z @ w
    for eta, d, x in ((0.8, 0.07, 0.15), (1., 0.07, 0.15),
                      (0.8, 0., 0.15), (0.8, 0.07, 0.)):
        q = 1 - eta
        raw, shared, latent = np.zeros((3, len(z)), dtype=complex)
        for s in subsets:
            other = tuple(i for i in range(m) if i not in s)
            # Raw law. Members of s share a common internal label. Other
            # photons each get a distinct label, or one shared label as a foil.
            args = q + eta*z
            term = (1-x)**len(s) * x**len(other) * fock_pgf(s, args)
            raw += term * math.prod(fock_pgf((i,), args) for i in other)
            shared += term * fock_pgf(other, args)
            # Latent law. Now s indexes surviving untagged photons. The
            # remaining inputs have loss or a surviving classical label.
            latent += ((eta*(1-x))**len(s) * interference[s]
                       * math.prod(q + x*eta*routed[:, i] for i in other))

        out_noise = np.exp(d * (z-1).sum(axis=1))
        raw *= out_noise
        shared *= out_noise
        latent *= np.exp(d * (routed-1).sum(axis=1))
        no_top_up = latent.copy()
        latent *= np.exp(d * ((z-1) @ residual))
        error = np.max(abs(raw-latent))
        tag_change = np.max(abs(raw-shared))
        missing_noise = np.max(abs(raw-no_top_up))
        require(error < 1e-12, "raw and simulated count PGFs disagree")
        if x:
            require(tag_change > 1e-5, "probe missed a shared tag")
        if d:
            require(missing_noise > 1e-5, "probe missed vacuum top-up")
        print(f"PGF {eta=} {d=} {x=}  error {error:.2e}  "
              f"shared tag {tag_change:.2e}  missing top-up {missing_noise:.2e}")


def rejection_gap(n, menu):
    """Compute the average any-antisymmetric rejection in the regular action."""
    basis = list(permutations(range(n)))
    index = {state: i for i, state in enumerate(basis)}
    identity = eye(len(basis), format="csr")
    reject = 0 * identity
    for matching in menu:
        accept = identity
        for a, b in matching:
            order = list(range(n))
            order[a], order[b] = order[b], order[a]
            swap = identity[[index[tuple(s[i] for i in order)] for s in basis]]
            accept = ((identity + swap) @ accept) / 2
        reject += (identity - accept) / len(menu)
    start = np.random.default_rng(23).normal(size=len(basis))
    values = eigsh(reject, k=2, which="SA", return_eigenvectors=False, v0=start)
    require(abs(min(values)) < 1e-10, "missing invariant vector")
    return max(values)


def six_port_certificate():
    """Apply an annihilating polynomial to the identity in the group algebra."""
    basis = list(permutations(range(6)))
    index = {v: i for i, v in enumerate(basis)}
    terms = []
    for shift in range(3):
        for bits in product((0, 1), repeat=3):
            order = list(range(6))
            for i, use in enumerate(bits):
                j = 3 + (i+shift) % 3
                if use:
                    order[i], order[j] = order[j], order[i]
            terms.append([index[tuple(v[i] for i in order)] for v in basis])
    # E = 24 times the rejection operator. All work is in Python integers.
    v = [1] + [0]*719
    for root in [0, 12, 14, 15, 18, 20, 24, 8]:
        if root == 8:
            require(any(v), "no eigenvalue 8")
        v = [(24-root)*v[i] - sum(v[g[i]] for g in terms) for i in range(720)]
    require(not any(v), "six-port polynomial")

    # Alternating Taylor bounds for exp(-1/50) and outward rational rates.
    z = Q(1, 50)
    hi = 1-z+z*z/2
    lo = hi-z**3/6
    b_lo, b_hi, p_lo = Q(1765, 10**6), Q(1766, 10**6), Q(2823, 10**5)
    prefactor = Q(1801, 10**6)
    require(b_lo <= prefactor*lo and prefactor*hi <= b_hi, "b interval")
    require(p_lo <= (prefactor+Q(81, 3000))*lo, "special bit lower bound")

    def prob(n, p, k):
        return math.comb(n, k)*p**k*(1-p)**(n-k)

    false_alarm = 1-sum(prob(1050, b_hi, k) for k in range(6))
    miss = sum(prob(350, p_lo, i)*prob(700, b_lo, j)
               for i in range(6) for j in range(6-i))
    require(false_alarm < Q(12, 1000) and miss < Q(34, 1000), "decision bounds")
    print(f"Exact six-port gap 1/3. Upper bounds {float(false_alarm):.7f}, "
          f"{float(miss):.7f} (rounded for display)")


def matching_checks():
    menu = [[(i, 3+(i+s) % 3) for i in range(3)] for s in range(3)]
    gap3 = rejection_gap(6, menu)
    gap2 = rejection_gap(6, menu[:2])
    require(abs(gap3 - 1/3) < 1e-10 and abs(gap2 - 1/4) < 1e-10, "six ports")
    complete = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]]
    gap4 = rejection_gap(4, complete)
    require(abs(gap4 - 1/2) < 1e-10, "four ports")
    print(f"Regular action gaps  K3,3 {gap3:.9f}  C6 {gap2:.9f}  K4 {gap4:.9f}")

    # An explicit slow one-excitation wave on cycles of increasing size.
    for n in (6, 12, 24, 48, 96):
        j = np.arange(n)
        v = np.sqrt(2/n) * np.cos(2*np.pi*j/n)
        require(abs(v.sum()) < 1e-12 and abs(v @ v - 1) < 1e-12, "wave")
        probs = (v - np.roll(v, -1))**2 / 2
        rates = [probs[k::2].sum() for k in range(2)]
        require(max(abs(p - math.sin(math.pi/n)**2) for p in rates) < 1e-12,
                "two-setting cycle witness")
    print("Both alternating matchings see the slow cycle wave at sin²(pi/n)")


if __name__ == "__main__":
    detector_rates()
    score_checks()
    moment_checks()
    distinct_label_pgfs()
    matching_checks()
    six_port_certificate()
