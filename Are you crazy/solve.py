import re
import hashlib
from math import gcd
from Crypto.Util.number import long_to_bytes

# 1. 读取并清洗数据
# 将 output.txt 的内容粘贴到这里，或者从文件读取
output_data = """
[在此处粘贴 output.txt 的全部内容]
"""

# 为了演示，我编写了一个简易的解析器来处理你提供的特定格式
def parse_output(data):
    # 移除 标签和换行符
    clean_data = re.sub(r'<.*?>', '', data)
    clean_data = clean_data.replace('\n', '').replace(' ', '')
    
    r_match = re.search(r'R=\[(.*?)\]', clean_data)
    if not r_match: return None, None, None
    R_str = r_match.group(1)
    R = [int(x) for x in R_str.split(',')]
    
    n_match = re.search(r'n=(\d+)', clean_data)
    n = int(n_match.group(1))
    
    c_match = re.search(r'c=(\d+)', clean_data)
    c = int(c_match.group(1))
    return R, n, c

def solve():
    print("[*] Reading output.txt...")
    try:
        with open('output.txt', 'r') as f:
            content = f.read()
    except FileNotFoundError:
        print("[-] output.txt not found. Please create it with the challenge data.")
        return

    R, n, c = parse_output(content)
    if not R:
        print("[-] Failed to parse data.")
        return

    print(f"[+] Loaded data. n has {n.bit_length()} bits.")

    # --- 1. 恢复 p 和 q ---
    v0_bits = ""
    for r_val in R:
        v0_bits += str(parinad(r_val))
    
    V0 = int(v0_bits, 2)
    # V1 是 V0 的反码 (注意位数为R的长度，即1024)
    V1 = V0 ^ ((1 << len(R)) - 1)

    p = 0
    if n % V0 == 0:
        p = V0
        print("[+] Found p using V0 pattern")
    elif n % V1 == 0:
        p = V1
        print("[+] Found p using V1 pattern")
    else:
        print("[-] Failed to recover p.")
        return

    q = n // p
    phi = (p - 1) * (q - 1)

    # --- 2. 恢复 e ---
    # e 也是 V0 或 V1
    e = 0
    if gcd(V0, phi) == 1:
        e = V0
        # 如果V0不行，下面会尝试V1吗？
        # 在这道题的设定里，通常只有一个满足条件，或者我们先试一个
    elif gcd(V1, phi) == 1:
        e = V1
    
    # 如果上面简单的判定不一定对，可以试着解密验证
    # 这里为了简单，假设如果 V0 互质就用 V0，否则 V1
    # 实际上更有可能的是：如果 p 取了 V1，e 对应的 input 是 r+0x10001，奇偶性可能翻转也可能不变
    # 最稳妥的方法是计算两个 d，看哪个能解出合理的 m（m < n）
    
    candidates_e = []
    if gcd(V0, phi) == 1: candidates_e.append(V0)
    if gcd(V1, phi) == 1: candidates_e.append(V1)

    m = 0
    for cand_e in candidates_e:
        try:
            d = pow(cand_e, -1, phi)
            # c = (m + sum(R))^e mod n
            val = pow(c, d, n)
            curr_m = (val - sum(R)) % n
            # 简单的启发式检查：m 应该是两个 512 bit 质数的乘积，也就是大约 1024 bit
            if curr_m.bit_length() > 1000 and curr_m.bit_length() < 1030:
                m = curr_m
                print(f"[+] Decryption successful with e ending in ...{str(cand_e)[-5:]}")
                break
        except:
            continue
            
    if m == 0:
        print("[-] Decryption failed.")
        return

    print(f"[+] Recovered m: {m}")

    # --- 3. Pollard's p-1 分解 m ---
    print("[*] Attempting Pollard's p-1 with HIGHER bound...")
    
    # 关键修正：这里范围要开大一点，覆盖到 104729
    sieve_limit = 120000  
    primes = []
    is_prime = [True] * sieve_limit
    for i in range(2, sieve_limit):
        if is_prime[i]:
            primes.append(i)
            for j in range(i*i, sieve_limit, i):
                is_prime[j] = False
    
    print(f"[*] Sieve complete. Max prime: {primes[-1]}")

    a = 2
    # 为了加速，我们可以分批做 GCD，或者直接乘完再做
    # 这里直接乘完，因为位数不多
    big_exponent = 1
    for p_val in primes:
        # 计算需要的指数 power，使得 p_val^power >= 2^512 (m1-1的最大可能因子大小)
        # 其实只要 > max_factor_in_smooth_part 即可，这里保守一点
        w = 1
        # 简单的优化：不需要每个素数都乘很高次，sieve_base里的大素数通常次数为1
        if p_val < 1000:
            while p_val ** w < (1 << 20): # 2^20
                w += 1
        else:
            w = 1 
        
        # 直接在指数上累乘，最后一次性模幂，或者分步模幂
        # 分步模幂比较稳，防止指数过大占内存（虽然 Python 自动处理大数）
        a = pow(a, p_val ** w, m)
    
    g = gcd(a - 1, m)
    
    if 1 < g < m:
        m1 = g
        m2 = m // g
        print(f"[+] Factored m successfully!")
        print(f"    m1 = {m1}")
        print(f"    m2 = {m2}")
        
        m1_md5 = hashlib.md5(long_to_bytes(m1)).hexdigest()
        m2_md5 = hashlib.md5(long_to_bytes(m2)).hexdigest()
        
        # 题目中 flag 格式是 m1_md5 然后 m2_md5，顺序可能需要试一下（通常小的在前或者按生成顺序）
        # 题目代码：m1=getPrime1, m2=getPrime1. 
        # m1 和 m2 地位等同，如果 flag 不对，尝试交换 md5 的位置
        flag = f'BITs2CTF{{{m1_md5}<*_*>{m2_md5}}}'
        print(f"\n[SUCCESS] FLAG: {flag}")
        
    else:
        print(f"[-] Factorization failed. g = {g}")
        if g == 1:
            print("    Bound was still too low?")
        elif g == m:
            print("    Bound was too high (unlikely for this ctf type) or unlucky base.")

if __name__ == '__main__':
    solve()