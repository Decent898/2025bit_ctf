from hashlib import md5
from Crypto.Cipher import AES
import re

# 读取output.txt并提取数据
with open("output.txt", "r") as f:
    content = f.read()

# 如果只有c，需要从task.py运行获取完整output
# 让我们先检查是否有p, q等信息
if 'p =' in content:
    # 完整输出
    exec(content)
else:
    # 只有c，需要手动运行task.py或者使用其他方式
    print("output.txt似乎不完整，正在尝试运行task.py...")
    import subprocess
    subprocess.run(["python", "task.py"])
    with open("output.txt", "r") as f:
        content = f.read()
    exec(content)

print(f"ra = {ra}")
print(f"rb = {rb}")
print(f"p = {p}")
print(f"q = {q}")
print(f"len(a) = {len(a)}, len(b) = {len(b)}")

# 现在要根据ra找出a的子集（在mod p意义下）
# 这是一个子集乘积问题

# 方法：遍历所有2^70的可能性太多，需要动态规划或其他技巧
# 但由于a的元素较小（最多50位），可以使用meet-in-the-middle攻击

def meet_in_the_middle_product(arr, target, modulo, split_point=None):
    """使用meet-in-the-middle方法求解子集乘积"""
    if split_point is None:
        split_point = len(arr) // 2
    
    # 第一半：生成所有可能的乘积
    products1 = {1: []}  # product -> indices
    current = 1
    for idx in range(split_point):
        new_products = {}
        for prod, indices in products1.items():
            # 不选这个元素
            new_products[prod] = indices
            # 选这个元素
            new_prod = (prod * arr[idx]) % modulo
            if new_prod not in new_products:
                new_products[new_prod] = indices + [idx]
            else:
                new_products[new_prod] = indices + [idx]
        products1 = new_products
    
    print(f"First half has {len(products1)} products")
    
    # 第二半：对每个乘积寻找匹配的第一半
    solutions = []
    products2 = {1: []}
    for idx in range(split_point, len(arr)):
        new_products = {}
        for prod, indices in products2.items():
            # 不选
            if prod not in new_products:
                new_products[prod] = indices
            # 选
            new_prod = (prod * arr[idx]) % modulo
            if new_prod not in new_products:
                new_products[new_prod] = indices + [idx]
        products2 = new_products
        
        # 检查是否有匹配
        for prod2, indices2 in products2.items():
            needed = (target * pow(prod2, modulo-2, modulo)) % modulo  # 模逆
            if needed in products1:
                solutions.append(products1[needed] + indices2)
    
    return solutions

# 尝试求解 ra 对应的 a 的子集
print("\n寻求解...")
try:
    # 由于a数组太大(70)，尝试不同的方法
    # 尝试简单的线性搜索或者LLL算法
    
    # 首先尝试小规模的meet-in-the-middle
    solutions_a = meet_in_the_middle_product(a, ra, p, split_point=35)
    print(f"Found {len(solutions_a)} solutions for a")
    
    if solutions_a:
        secret_bits_70 = [0] * 70
        for idx in solutions_a[0]:
            secret_bits_70[idx] = 1
        
        # 类似地处理 b
        solutions_b = meet_in_the_middle_product(b, rb, q, split_point=25)
        print(f"Found {len(solutions_b)} solutions for b")
        
        if solutions_b:
            secret_bits_50 = [0] * 50
            for idx in solutions_b[0]:
                secret_bits_50[idx] = 1
            
            # 重建secret
            secret_recovered = 0
            for i in range(70):
                if secret_bits_70[i]:
                    secret_recovered |= (1 << i)
            for i in range(50):
                if secret_bits_50[i]:
                    secret_recovered |= (1 << (i + 70))
            
            print(f"Recovered secret: {secret_recovered}")
            print(f"Original secret: {secret}")
            
            if secret_recovered == secret:
                # 解密
                key = md5(str(secret_recovered).encode()).hexdigest()[16:].encode()
                cipher = AES.new(key, AES.MODE_ECB)
                decrypted = cipher.decrypt(bytes.fromhex(c))
                print(f"Decrypted: {decrypted}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
