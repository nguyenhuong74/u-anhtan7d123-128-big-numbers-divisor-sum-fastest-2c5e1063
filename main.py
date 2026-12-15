"""Sum of divisors sigma(X) for up to 128 integers below 2^62.

Factor each X (small-prime trial division, deterministic Miller-Rabin
for < 2^64, Pollard's rho with Brent cycle search), then multiply the
geometric series (p^(e+1)-1)/(p-1) over its prime powers.
"""
import os
from math import gcd, isqrt, prod

# Primes below 1000 and their product: one gcd against the product
# tells whether trial division can find anything at all.
SMALL = [n for n in range(2, 1000)
         if all(n % p for p in range(2, isqrt(n) + 1))]
PRIMORIAL = prod(SMALL)


def is_prime(n):
    """Deterministic Miller-Rabin for n < 2^64 (known 7-base set).

    Only called on odd n with no prime factor below 1000 (or a prime
    below 1000 left over from trial division), so no small-case sieve.
    """
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """A nontrivial factor of composite n, Pollard-Brent, batched gcd.

    Tries polynomial x^2 + c for c = 1, 2, ... so a cycle that closes
    without a factor just moves on to the next constant.
    """
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:  # batch overshot: replay it one step at a time
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    """Add the prime factorization of n into dict out (prime -> exp)."""
    if n == 1:
        return
    if gcd(n, PRIMORIAL) > 1:
        for p in SMALL:
            if p * p > n:
                break
            while n % p == 0:
                out[p] = out.get(p, 0) + 1
                n //= p
            if n == 1:
                return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    root = isqrt(n)
    if root * root == n:  # square: factor the root, double exponents
        sub = {}
        factor(root, sub)
        for p, e in sub.items():
            out[p] = out.get(p, 0) + 2 * e
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x, cache):
    if x not in cache:
        fac = {}
        factor(x, fac)
        total = 1
        for p, e in fac.items():
            total *= (pow(p, e + 1) - 1) // (p - 1)
        cache[x] = total
    return cache[x]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name)) as fh:
        nums = list(map(int, fh.read().split()))
    cache = {}
    answers = [str(sigma(x, cache)) for x in nums[1:1 + nums[0]]]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
