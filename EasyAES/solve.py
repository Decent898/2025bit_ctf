from Crypto.Cipher import AES
from Crypto.Util.number import long_to_bytes, bytes_to_long

# 题目给出的数据
key_xor_iv = 54755426038978086460310747316994556563126341157253266647920514387148480709140
enc_flag = b'K\x04?\'\xc1<\xe0\x15\xd2i\x8b\xb1"9?)\x1a\xb3)\xd6a\xfa\x9c\x84*\x0fi\xf7\xa4\x85\xd2\x1d'

def solve():
    # 暴力破解所有可能的2字节密钥
    for i in range(0x10000):  # 2^16 = 65536 种可能
        # 构造密钥：将2字节重复16次
        two_bytes = i.to_bytes(2, 'big')
        key = two_bytes * 16
        
        # 根据 key XOR iv = known_value 计算 iv
        key_long = bytes_to_long(key)
        iv_long = key_long ^ key_xor_iv
        iv = long_to_bytes(iv_long, 16)
        
        try:
            # 尝试解密
            cipher = AES.new(key, AES.MODE_CBC, iv)
            plaintext = cipher.decrypt(enc_flag)
            
            # 检查是否是有效的flag（通常包含可打印字符）
            # CTF的flag通常以flag{或类似格式开头
            if b'flag{' in plaintext.lower() or b'ctf{' in plaintext.lower():
                print(f"[+] 找到密钥！")
                print(f"密钥的2字节: {two_bytes.hex()}")
                print(f"完整密钥: {key.hex()}")
                print(f"IV: {iv.hex()}")
                print(f"明文: {plaintext}")
                return plaintext
            
            # 或者检查是否全部是可打印ASCII字符
            if all(32 <= b < 127 for b in plaintext):
                print(f"[+] 可能找到了！密钥2字节: {two_bytes.hex()}")
                print(f"明文: {plaintext}")
                
        except Exception as e:
            # 解密失败，继续尝试下一个密钥
            continue
        
        # 显示进度
        if i % 10000 == 0:
            print(f"进度: {i}/65536")
    
    print("[-] 未找到有效密钥")
    return None

if __name__ == "__main__":
    print("开始暴力破解...")
    solve()