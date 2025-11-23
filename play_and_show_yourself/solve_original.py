#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CTF solve script for knapsack cipher challenge
从 ra、rb 和数组推导 secret
"""

from hashlib import md5
from Crypto.Cipher import AES
import sys
from itertools import combinations

# 读取并解析 output.txt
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
a = data.get('a', [])
b = data.get('b', [])
ra = data.get('ra')
rb = data.get('rb')
secret_provided = data.get('secret')

print(f"[*] Data loaded:")
print(f"    len(a) = {len(a)}, len(b) = {len(b)}")
print(f"    ra = {ra}")
print(f"    rb = {rb}")
print(f"    secret provided = {secret_provided is not None}")
print()

if secret_provided:
    secret = secret_provided
    print(f"[+] Using provided secret: {secret}")
else:
    print("[*] Secret not provided, need to find it from ra and rb...")
    
    # 子集乘积求解策略
    # 由于 a 有 70 个元素，b 有 50 个元素，总共 120 个，brute force 2^120 不可行
    # 但我们可以用动态规划或其他启发式方法
    
    print("[*] Attempting to find subset for a...")
    
    # 策略 1: 尝试小规模的子集
    # 对于生成的 ra，通常是所有数字的乘积或其中大多数
    
    found_a_mask = None
    found_b_mask = None
    
    # 快速检查：所有数字乘积
    all_a_prod = 1
    for num in a:
        all_a_prod *= num
    
    all_b_prod = 1
    for num in b:
        all_b_prod *= num
    
    print(f"    Product of all a: {all_a_prod}")
    print(f"    Product of all b: {all_b_prod}")
    print(f"    ra == product(a): {all_a_prod == ra}")
    print(f"    rb == product(b): {all_b_prod == rb}")
    
    if all_a_prod == ra and all_b_prod == rb:
        # 全选
        found_a_mask = (1 << len(a)) - 1
        found_b_mask = (1 << len(b)) - 1
        print("[+] Found: all elements")
    else:
        # 需要更复杂的搜索
        # 使用 meet-in-the-middle 方法
        print("[*] Using meet-in-the-middle approach...")
        
        # 分割 a 数组
        mid_a = len(a) // 2
        left_a = a[:mid_a]
        right_a = a[mid_a:]
        
        # 生成左边的所有子集乘积
        print(f"    Generating products for first {mid_a} elements of a...")
        left_products = {}
        for mask in range(1 << len(left_a)):
            prod = 1
            for i in range(len(left_a)):
                if mask & (1 << i):
                    prod *= left_a[i]
            if prod not in left_products:
                left_products[prod] = []
            left_products[prod].append(mask)
        
        print(f"    Generated {len(left_products)} unique products")
        
        # 对右边进行匹配
        print(f"    Searching for matching products...")
        for mask_r in range(1 << len(right_a)):
            prod_r = 1
            for i in range(len(right_a)):
                if mask_r & (1 << i):
                    prod_r *= right_a[i]
            
            # 需要 prod_l * prod_r == ra
            if ra % prod_r == 0:
                needed = ra // prod_r
                if needed in left_products:
                    print(f"[+] Found matching subset for a!")
                    found_a_mask = mask_r | (left_products[needed][0] << mid_a)
                    break
        
        # 同样处理 b
        mid_b = len(b) // 2
        left_b = b[:mid_b]
        right_b = b[mid_b:]
        
        print(f"    Generating products for first {mid_b} elements of b...")
        left_products_b = {}
        for mask in range(1 << len(left_b)):
            prod = 1
            for i in range(len(left_b)):
                if mask & (1 << i):
                    prod *= left_b[i]
            if prod not in left_products_b:
                left_products_b[prod] = []
            left_products_b[prod].append(mask)
        
        print(f"    Generated {len(left_products_b)} unique products")
        
        print(f"    Searching for matching products...")
        for mask_r in range(1 << len(right_b)):
            prod_r = 1
            for i in range(len(right_b)):
                if mask_r & (1 << i):
                    prod_r *= right_b[i]
            
            if rb % prod_r == 0:
                needed = rb // prod_r
                if needed in left_products_b:
                    print(f"[+] Found matching subset for b!")
                    found_b_mask = mask_r | (left_products_b[needed][0] << mid_b)
                    break
    
    if found_a_mask is not None and found_b_mask is not None:
        # 构建 secret
        secret = found_a_mask | (found_b_mask << len(a))
        print(f"[+] Found secret: {secret}")
    else:
        print("[-] Could not find secret")
        sys.exit(1)

# 计算 MD5 密钥
print(f"\n[*] Computing MD5 key from secret...")
secret_bytes = secret.to_bytes(16, byteorder='big')
md5_hash = md5(secret_bytes).digest()
print(f"    MD5: {md5_hash.hex()}")

# 解密 AES
print(f"[*] Decrypting flag...")
c_bytes = bytes.fromhex(c)
cipher = AES.new(md5_hash, AES.MODE_ECB)
flag = cipher.decrypt(c_bytes)

print(f"\n[+] Flag: {flag}")
try:
    print(f"    Decoded: {flag.decode('utf-8', errors='ignore')}")
except:
    pass
