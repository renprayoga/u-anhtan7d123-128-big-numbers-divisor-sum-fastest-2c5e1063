"""Sigma(X) for up to 128 integers below 2^62: primorial-chunk gcds strip
small factors, deterministic 7-base Miller-Rabin (< 2^64) decides primes,
Pollard-Brent (batched gcd, fresh constant on failure) splits the rest.
Perfect squares factor their root once; repeats come from a cache."""
import os
from math import gcd, isqrt

# Primes below 1000, grouped into primorial chunks under 2^62 so one gcd
# per chunk tells whether any of its primes divide the number.
_sieve = bytearray(b"\x01") * 1000
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i:: _i] = b"\x00" * len(_sieve[_i * _i:: _i])
PRIMES = [i for i in range(2, 1000) if _sieve[i]]
CHUNKS = []
_prod, _group = 1, []
for _p in PRIMES:
    if _prod * _p >= 1 << 62:
        CHUNKS.append((_prod, _group))
        _prod, _group = 1, []
    _prod *= _p
    _group.append(_p)
CHUNKS.append((_prod, _group))

BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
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


def brent(n):
    """One nontrivial factor of composite n."""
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
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1  # cycle closed without a factor: new polynomial


def factor(n, out):
    """Append the prime factors of n (with multiplicity) to out."""
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n and r > 1:
        sub = []
        factor(r, sub)
        out += sub + sub
        return
    if is_prime(n):
        out.append(n)
        return
    d = brent(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    factors = []
    n = x
    for prod, group in CHUNKS:
        if n == 1:
            break
        if gcd(n, prod) > 1:
            for p in group:
                while n % p == 0:
                    factors.append(p)
                    n //= p
                if n == 1:
                    break
    factor(n, factors)
    factors.sort()
    total, i = 1, 0
    while i < len(factors):
        p, term = factors[i], 1
        while i < len(factors) and factors[i] == p:
            term = term * p + 1
            i += 1
        total *= term
    return total


def main():
    names = os.listdir("/input") if os.path.isdir("/input") else []
    if names:
        with open("/input/" + names[0], "rb") as fh:
            data = fh.read()
    else:
        import sys
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    cache, lines = {}, []
    for x in nums[1:1 + nums[0]] if nums else []:
        if x not in cache:
            cache[x] = sigma(x)
        lines.append(str(cache[x]))
    out = ("\n".join(lines) + "\n") if lines else ""
    if names:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + names[0][:-3] + ".out", "w") as fh:
            fh.write(out)
    else:
        import sys
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
