import hashlib
from Crypto.Util.number import *
import math

def parinad(n):
    return bin(n)[2:].count('1') % 2

def solve():
    # Read data from output.txt
    try:
        with open(r'd:\Programming2\ctf\Are you crazy\output.txt', 'r') as f:
            content = f.read()
    except FileNotFoundError:
        print("output.txt not found")
        return

    # Parse R, n, c
    try:
        # Remove variable names and brackets
        content = content.replace('R =', '').replace('n =', '').replace('c =', '')
        content = content.replace('[', '').replace(']', '').replace('(', '').replace(')', '')
        
        # Split by whitespace or commas
        # The file structure is likely:
        # num1, num2, ... numK
        # n_val
        # c_val
        # So we can just split by commas and newlines
        tokens = [x.strip() for x in content.replace(',', ' ').split() if x.strip()]
        
        # The last two tokens should be n and c
        c = int(tokens[-1])
        n = int(tokens[-2])
        R = [int(x) for x in tokens[:-2]]
        
        print(f"Loaded R with {len(R)} elements")
        print(f"n = {n}")
        print(f"c = {c}")
    except Exception as e:
        print(f"Parsing error: {e}")
        # Debug print
        print("First 100 chars of content:", content[:100])
        return
    
    # 1. Recover p
    # p_i = popcount(r) + popcount(R_i) (mod 2)
    # p_i = P_r ^ P_Ri
    
    P_R = [parinad(x) for x in R]
    
    # Try P_r = 0
    p_bits_0 = [0 ^ x for x in P_R]
    p_0 = int(''.join(str(b) for b in p_bits_0), 2)
    
    # Try P_r = 1
    p_bits_1 = [1 ^ x for x in P_R]
    p_1 = int(''.join(str(b) for b in p_bits_1), 2)
    
    p = None
    if n % p_0 == 0:
        p = p_0
        print("Found p with P_r = 0")
    elif n % p_1 == 0:
        p = p_1
        print("Found p with P_r = 1")
    else:
        print("Failed to find p with standard order. Trying reversed...")
        p_0_rev = int(''.join(str(b) for b in reversed(p_bits_0)), 2)
        p_1_rev = int(''.join(str(b) for b in reversed(p_bits_1)), 2)
        
        if n % p_0_rev == 0:
            p = p_0_rev
            print("Found p with P_r = 0 (reversed)")
        elif n % p_1_rev == 0:
            p = p_1_rev
            print("Found p with P_r = 1 (reversed)")
            
    if p is None:
        print("Could not factor n")
        return

    q = n // p
    print(f"p = {p}")
    print(f"q = {q}")
    
    phi = (p - 1) * (q - 1)
    
    # 2. Recover e
    # e_i = popcount(r + 0x10001) + popcount(R_i) (mod 2)
    # e_i = P_r_new ^ P_Ri
    
    e_bits_0 = [0 ^ x for x in P_R]
    e_0 = int(''.join(str(b) for b in e_bits_0), 2)
    
    e_bits_1 = [1 ^ x for x in P_R]
    e_1 = int(''.join(str(b) for b in e_bits_1), 2)
    
    candidates_e = [e_0, e_1]
    
    # Add reversed candidates just in case
    e_0_rev = int(''.join(str(b) for b in reversed(e_bits_0)), 2)
    e_1_rev = int(''.join(str(b) for b in reversed(e_bits_1)), 2)
    candidates_e.extend([e_0_rev, e_1_rev])
    
    sum_R = sum(R)
    
    for i, e_cand in enumerate(candidates_e):
        print(f"Checking candidate e_{i}: {e_cand}")
        g = GCD(e_cand, phi)
        if g != 1:
            print(f"  GCD(e, phi) = {g} != 1")
            continue
            
        try:
            d = inverse(e_cand, phi)
            val = pow(c, d, n)
            m_cand = (val - sum_R) % n
            
            print(f"  m_cand bit length: {m_cand.bit_length()}")
            
            # Check if m_cand looks valid (approx 1024 bits)
            if m_cand.bit_length() > 1030 or m_cand.bit_length() < 1000:
                print("  Invalid bit length")
                continue
                
            print(f"Trying to factor m candidate with e={e_cand}")
            factor = pollard_pm1(m_cand)
            if factor and factor != 1 and factor != m_cand:
                m1 = factor
                m2 = m_cand // m1
                print(f"Found factors: {m1}, {m2}")
                
                # Verify
                m1_bytes = long_to_bytes(m1)
                m2_bytes = long_to_bytes(m2)
                
                md5_m1 = hashlib.md5(m1_bytes).hexdigest()
                md5_m2 = hashlib.md5(m2_bytes).hexdigest()
                
                flag = 'BITs2CTF{'+md5_m1+'<*_*>'+md5_m2+'}'
                print(f"Flag: {flag}")
                return
            else:
                print("  Pollard p-1 failed to find a factor")
        except Exception as e:
            print(f"Error with e={e_cand}: {e}")
            continue

def pollard_pm1(n):
    # sieve_base contains small primes.
    # We need to raise a to the power of LCM(1..B).
    # Or just product of primes^k.
    
    a = 2
    # Use sieve_base from Crypto.Util.number
    # If not available, generate some primes
    primes = sieve_base
    
    for p in primes:
        # We want p^k approx 2^512 (since factors are 512 bits)
        # Actually p-1 divides m1-1.
        # m1-1 is product of primes from sieve_base.
        # We don't know the max power of each prime.
        # But since m1 is 512 bits, the sum of logs is 512.
        # A safe bet is to use a large exponent for small primes.
        
        limit = int(math.log(2**512, p)) + 1
        a = pow(a, pow(p, limit), n)
        
    g = GCD(a - 1, n)
    return g

if __name__ == '__main__':
    solve()
