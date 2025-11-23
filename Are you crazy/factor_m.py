import math
from math import gcd
from Crypto.Util.number import long_to_bytes

# paste the m value you decrypted here
m = 12193880263083135724901416877297187887375674672601410667286696713498899108062081257111266573029420892699764705637826890057369223306935802821766985916657425076258163499513855318348421988824576664562783297315042922480704346416312124117093881640097052755044705814786044940049212838673557236080954807580765634974617

# helper: simple prime sieve for primes up to limit

def primes_up_to(n):
    sieve = bytearray(b"\x01") * (n+1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(n**0.5)+1):
        if sieve[p]:
            step = p
            start = p*p
            sieve[start:n+1:step] = b"\x00" * ((n - start)//step + 1)
    return [i for i, isprime in enumerate(sieve) if isprime]

# Pollard p-1 implementation with configurable bound B

def pollard_pminus1(n, B, bases=[2,3,5,7,11]):
    print(f"[*] Trying p-1 with B={B} bases={bases}")
    primes = primes_up_to(B)
    for a0 in bases:
        a = a0 % n
        for q in primes:
            # raise a to q^{k} where q^{k} <= B
            e = 1
            while q ** (e+1) <= B:
                e += 1
            a = pow(a, pow(q, e), n)
        g = math.gcd(a-1, n)
        if 1 < g < n:
            return g
    return None

# try a sequence of increasing bounds
bounds = [1000, 5000, 10000, 50000, 100000, 300000, 500000, 1000000]
for B in bounds:
    g = pollard_pminus1(m, B)
    if g:
        print('[+] Found factor g:', g)
        other = m // g
        print('[+] other', other)
        print('[+] md5s:')
        import hashlib
        print('m1_md5', hashlib.md5(long_to_bytes(g)).hexdigest())
        print('m2_md5', hashlib.md5(long_to_bytes(other)).hexdigest())
        break
else:
    print('[-] p-1 failed at given bounds')

# If we reach here, optionally try pyecm
try:
    import pyecm
except Exception as e:
    pyecm = None
    print('[*] pyecm not available:', e)

if not pyecm:
    print('[*] Install pyecm (pip install pyecm) to try ECM factoring')
else:
    print('[*] Trying pyecm ECM')
    factors = []
    def proc(f):
        factors.append(f)
        return False
    pyecm.factors(m, False, 50, 3, proc)
    print('ecm found factors:', factors)
