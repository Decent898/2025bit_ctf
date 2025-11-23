from cryptography.hazmat.primitives.ciphers import Cipher, algorithms
from cryptography.hazmat.backends import default_backend
from Crypto.Util.number import long_to_bytes
import random

# ==========================================
# 1. 请在这里填入题目给出的输出值
# ==========================================
# 示例值 (请替换为你实际拿到的):
given_k1=89156737880809474145449532029493055444849328922741582677584755390029529653680
given_n1=20979402206073728478533457085044507592
given_hex_data = "a8c123f27ed9d34a6040a98f0b9d5e22930ca34bd3195e27a1e73725aba2f3eff888" # 填入 加密后: 后面的十六进制字符串

# ==========================================
# 2. 解密函数
# ==========================================
def chacha20_decrypt(ciphertext, key, nonce):
    # 创建 Cipher 对象，ChaCha20 不需要填充，是流密码
    cipher = Cipher(algorithms.ChaCha20(key, nonce), None, default_backend())
    decryptor = cipher.decryptor()
    return decryptor.update(ciphertext)

if __name__ == '__main__':
    # 将十六进制密文转为字节
    ciphertext = bytes.fromhex(given_hex_data)

    print("[*] 开始爆破种子 (0-99)...")

    # 3. 爆破 0-99 的种子
    for seed_guess in range(100):
        # 重置随机数种子
        random.seed(seed_guess)
        
        # 按照题目逻辑生成 k2 和 n2
        k2_guess = random.getrandbits(128)
        n2_guess = random.getrandbits(64)
        
        # 计算最终的 Key 和 Nonce
        # key = k1 ^ k2
        # nonce = n1 ^ n2
        k_int = given_k1 ^ k2_guess
        n_int = given_n1 ^ n2_guess
        
        # 转为字节，注意长度对齐
        # k1 原本是 32 字节 (os.urandom(32))
        # n1 原本是 16 字节 (os.urandom(16))
        key = long_to_bytes(k_int).rjust(32, b'\x00')
        nonce = long_to_bytes(n_int).rjust(16, b'\x00')

        try:
            # 尝试解密
            plaintext = chacha20_decrypt(ciphertext, key, nonce)
            
            # 4. 检查结果是否包含 flag 特征
            # 通常 flag 格式为 flag{...} 或类似
            if b'flag' in plaintext or b'{' in plaintext:
                print(f"\n[+] 爆破成功！种子为: {seed_guess}")
                print(f"[+] Flag: {plaintext.decode('utf-8', errors='ignore')}")
                # break
        except Exception as e:
            # 如果解密报错或者编码错误，继续下一个
            continue
            
    print("[*] 爆破结束")