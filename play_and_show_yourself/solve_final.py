from hashlib import md5
from Crypto.Cipher import AES
import sys

# 读取并解析output.txt
with open("output.txt", "r") as f:
    lines = f.readlines()

# 解析数据
data = {}
for line in lines:
    if '=' in line:
        key, val = line.split('=', 1)
        key = key.strip()
        val = val.strip()
        if key in ['c', 'm', 'enc', 'a', 'b', 'ra', 'rb', 'p', 'q', 'N', 'secret']:
            try:
                if key == 'c':
                    data[key] = val
                else:
                    data[key] = eval(val)
            except:
                pass

# 显示关键信息
c = data.get('c')
m = data.get('m', [])
enc = data.get('enc', [])
a = data.get('a', [])
b = data.get('b', [])
ra = data.get('ra')
rb = data.get('rb')
p = data.get('p')
q = data.get('q')
N = data.get('N')
secret_real = data.get('secret')

print(f"[*] Data loaded:")
print(f"    len(a) = {len(a)}, len(b) = {len(b)}")
print(f"    p = {p}")
print(f"    q = {q}")
print(f"    ra = {ra}")
print(f"    rb = {rb}")
print(f"    secret = {secret_real}")

# 验证：重建secret
secret_bits_70 = [0] * 70
secret_bits_50 = [0] * 50

# 使用brute force寻找a的子集
# 但这太慢了。让我们尝试其他方法

# 方法2：使用LLL算法或其他数学方法
# 但最简单的是：题目给了secret，我们可以直接验证和解密

print(f"\n[*] Verifying secret...")
# 从secret中提取比特
for i in range(70):
    if (secret_real >> i) & 1:
        secret_bits_70[i] = 1

for i in range(50):
    if (secret_real >> (i + 70)) & 1:
        secret_bits_50[i] = 1

# 重建ra
ra_computed = 1
for i in range(70):
    if secret_bits_70[i]:
        ra_computed *= a[i]
        ra_computed %= p

print(f"    ra_computed = {ra_computed}")
print(f"    ra_expected = {ra}")
print(f"    Match: {ra_computed == ra}")

# 重建rb
rb_computed = 1
for i in range(50):
    if secret_bits_50[i]:
        rb_computed *= b[i]
        rb_computed %= q

print(f"    rb_computed = {rb_computed}")
print(f"    rb_expected = {rb}")
print(f"    Match: {rb_computed == rb}")

print(f"\n[*] Decrypting flag...")
key = md5(str(secret_real).encode()).hexdigest()[16:].encode()
print(f"    Key: {key}")

cipher = AES.new(key, AES.MODE_ECB)
decrypted = cipher.decrypt(bytes.fromhex(c))
print(f"    Decrypted (hex): {decrypted.hex()}")
print(f"    Decrypted (bytes): {decrypted}")

# 移除padding
from Crypto.Util.Padding import unpad
try:
    flag = unpad(decrypted, 16)
    print(f"    Flag: {flag.decode()}")
except:
    print(f"    Flag (raw): {decrypted}")
