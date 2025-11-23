import hashlib
import sympy
from Crypto.Util.number import *
import argparse

# defaults (placeholders)
flag = 'BITs2CTF{******}'
secret = '******'

# allow overriding via command-line for easier testing
parser = argparse.ArgumentParser(description='babyrsa encrypt helper')
parser.add_argument('--flag', type=str, help='flag string (expected length 38)')
parser.add_argument('--secret', type=str, help='secret string')
args = parser.parse_args()
if args.flag:
	flag = args.flag
if args.secret:
	secret = args.secret

assert len(flag) == 38, f"flag length is {len(flag)}, expected 38"

# use integer division to get an integer index
half = len(flag) // 2

# ensure we pass bytes to bytes_to_long
flag1 = flag[:half]
flag2 = flag[half:]

secret_bytes = secret if isinstance(secret, bytes) else secret.encode()
secret_num = getPrime(1024) * bytes_to_long(secret_bytes)

p = sympy.nextprime(secret_num)
q = sympy.nextprime(p)

N = p * q

e = 0x10001

F1 = bytes_to_long(flag1.encode())
F2 = bytes_to_long(flag2.encode())

c1 = F1 + F2
c2 = pow(F1, 3) + pow(F2, 3)
assert(c2 < N)

m1 = pow(c1, e, N)
m2 = pow(c2, e, N)

output = open('secret', 'w')
output.write('N=' + str(N) + '\n')
output.write('m1=' + str(m1) + '\n')
output.write('m2=' + str(m2) + '\n')
output.close()