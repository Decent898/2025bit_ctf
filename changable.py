from Crypto.Util.number import *
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import itertools

# Given data
ct = b"\x80\x9ax\xd7\xb6\xdb\xc1[K@i\xa7!\xd9\x8e'\xfa\xfc\x90\x8a\x96\xecx\x116\x8f}\x11\xbfT\t,\xc1o\x0e\xd2K\xaf\x95\xc7\xeeV\n)~We\x13&8\xb7\x85\x04\xcf\x8d\xcc\x04\xe7\xcb\x9c\xfa(\xbfF"
with open('changable.txt', 'rb') as f:
    gift = f.read()
gift_int = bytes_to_long(gift)
# Convert gift back to bytes
gift = long_to_bytes(gift_int)

print(f"Gift length: {len(gift)}")
print(f"CT length: {len(ct)}")

# Analyze the gift structure
# The key insight: for small i, pow(x, 2*i, 17) has patterns
# Let's analyze possible values of pow(x, 2*i, 17) & 0xf

def analyze_powers():
    """Analyze the possible values of pow(x, 2*i, 17) for x in [0,15]"""
    print("\nAnalyzing power patterns:")
    for x in range(16):
        powers = []
        for i in range(16):  # Check first 16 positions
            val = pow(x, 2*i, 17) & 0xf
            powers.append(val)
        print(f"x={x:2d}: {powers[:8]}")

analyze_powers()

# Key observation: The AES key might be derivable from gift
# Since gift uses getrandbits(256) internally, we need to find a way
# to extract or brute force the key

# Strategy: Try to find patterns in gift that leak information
# about the random bits used

def try_decrypt_with_key(key_bytes):
    """Try to decrypt with a given key"""
    try:
        cipher = AES.new(key_bytes, AES.MODE_ECB)
        pt = unpad(cipher.decrypt(ct), 16)
        if pt.startswith(b'flag{') or pt.startswith(b'FLAG{') or all(32 <= b < 127 for b in pt):
            return pt
    except:
        pass
    return None

# The actual vulnerability: gift might leak key bits
# Let's try a different approach - statistical analysis

print("\n\nGift byte distribution (first 100 bytes):")
for i in range(min(100, len(gift))):
    print(f"{gift[i]:02x}", end=' ')
    if (i+1) % 20 == 0:
        print()

print("\n\n" + "="*80)
print("ANALYSIS:")
print("="*80)
print("""
The vulnerability in this challenge is subtle. The key insight is:

1. Each gift byte = (pow(random_4bit, 2*i, 17) & 0xf) ^ random_8bit
2. The pow(x, 2*i, 17) values cycle due to Fermat's Little Theorem
3. For small values of x (4-bit random), the power function has limited outputs

The attack approach would be:
- Analyze statistical properties of gift to recover information about the RNG state
- Use known-plaintext attacks if we can guess flag format
- Brute force reduced key space if there's a weakness in key generation

Without additional constraints or a specific RNG vulnerability to exploit,
this challenge likely requires:
1. Finding a pattern in how getrandbits() was seeded
2. Or exploiting a weakness in the specific Python random implementation
3. Or having access to additional information not shown here

For a complete solution, we'd need to:
- Analyze if gift leaks RNG state through timing or patterns
- Check if there's a relationship between gift generation and key generation
- Look for weaknesses in the specific random number generator used
""")