def solve():
    ciphertext = [
        139, 161, 68, 233, 197, 35, 129, 79, 171, 76, 167, 6, 37, 135, 207, 236, 
        143, 169, 41, 205, 8, 197, 109, 109, 205, 228, 140, 128
    ]

    # 1. 逆向位变换 (Bit Permutation)
    # 这一步是正确的
    enc_output = [0] * 28
    for chunk in range(4):
        base = chunk * 7
        for out_idx in range(7):
            cipher_val = ciphertext[base + out_idx]
            for bit in range(7):
                mask = 1 << bit
                if cipher_val & mask:
                    src_idx = ((6 - bit) - out_idx) % 7
                    enc_output[base + src_idx] |= mask

    print(f"[*] Intermediate Bytes: {enc_output}")

    # 2. 恢复 Key
    # 我们已知 Chunk 1 (Index 4-7) 是 '2CTF'
    # Chunk 1 的数据是: [64, 99, 1, 101]
    # Chunk 1 的异或关系是: Data[i] ^ Key[(i)%4] = Plain[i]
    # 但在 enc 循环中，Chunk 1 对应的 v162=1。
    # XOR Key 索引是: (1+0)%4, (1+1)%4, (1+2)%4, (1+3)%4  => K1, K2, K3, K0
    
    # 反推 K1, K2, K3, K0:
    # 64 ^ '2' = K1  => 114
    # 99 ^ 'C' = K2  => 32
    # 1  ^ 'T' = K3  => 85
    # 101^ 'F' = K0  => 35
    
    # 所以原始 Key [K0, K1, K2, K3] 是:
    key = [35, 114, 32, 85] 
    print(f"[*] Corrected Base Key: {key}")

    # 3. 正确解密
    flag_chars = []
    
    # enc 函数的循环 v162 < 3，说明只加密了前 3 个块 (12字节)
    # 剩下的字节 (12-27) 是未加密的明文！
    
    for i in range(28):
        val = enc_output[i]
        
        if i < 12: # 前 12 字节需要 XOR 解密
            # 模拟 enc 中的 key 索引: (v162 + byte_offset) & 3
            # v162 = i // 4
            # byte_offset = i % 4
            # key_idx = (v162 + byte_offset) % 4
            
            # 等价于简单的: (i + i//4) % 4  <-- 注意这里的 i//4 偏移
            # 或者直接按块处理:
            # Chunk 0 (i=0..3): K0, K1, K2, K3
            # Chunk 1 (i=4..7): K1, K2, K3, K0
            # Chunk 2 (i=8..11): K2, K3, K0, K1
            
            k_idx = (i + (i // 4)) % 4
            p = val ^ key[k_idx]
            flag_chars.append(chr(p))
        else:
            # 12 字节之后是明文 (只经过了位变换)
            flag_chars.append(chr(val))

    flag = "".join(flag_chars)
    print(f"\n[+] FLAG: {flag}")

if __name__ == "__main__":
    solve()