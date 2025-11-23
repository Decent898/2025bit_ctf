Babyrsa (CTF) — 解题报告

题目要点

- 给出一个 RSA 风格的加密脚本 `encrypt.py`：
  - 使用 sympy.nextprime() 产生 `p`，`q = nextprime(p)`，并构造 N = p*q。注意 p,q 是相邻的质数。
  - 令 e = 0x10001。
  - 将 flag 分成两半 F1, F2（把 flag 字符串均分），计算 c1 = F1 + F2, c2 = F1^3 + F2^3，并对它们分别进行 RSA 加密得到 m1 = c1^e mod N, m2 = c2^e mod N。
  - 程序把 N、m1、m2 写到输出文件 `secret`。

关键弱点

- p 和 q 是通过 `sympy.nextprime` 生成的相邻质数，它们在数值上非常接近，所以 `sqrt(N)` 附近会同时存在 p 和 q。可用简单的搜索（或 Fermat 分解法/在 sqrt(N) 周围查找质数除数）来分解 N。
- c2 = F1^3 + F2^3 明文被约束为小于 N（encrypt.py 中有 assert(c2 < N)），因此解密得到的 M2 恰好是 F1^3 + F2^3（没有模还原的混淆）。

解题思路

1. 读取 N, m1, m2（题目提供的 secret 文件）。
2. 在 sqrt(N) 附近搜索 p 或 q（使用 sympy.nextprime / prevprime 或简单循环）以快速分解 N。
3. 计算 phi = (p-1)*(q-1) 并求 d = e^{-1} (mod phi)。
4. 用 d 对 m1, m2 进行解密得到 M1 = F1 + F2 和 M2 = F1^3 + F2^3。
5. 利用恒等式 x^3 + y^3 = (x+y)((x+y)^2 - 3xy)，从 M1 和 M2 求出 xy：
     3xy = M1^2 - M2 / M1
   所以 xy = (M1^2 - M2 / M1) / 3。
6. 得到 x+y 与 xy 后，解二次方程 t^2 - (x+y)*t + xy = 0，求得 x = F1, y = F2。
7. 把整数转换回字节，组合并得到 flag（两种拼接顺序可试，题目通常会给出 "BITs2CTF{...}" 的格式）。

示例脚本（workspace 中的 `solve_babyrsa.py` 已实现）：
- 分解 N（在 sqrt(N) 附近用 nextprime/prevprime 搜索）
- 计算私钥 d
- 解密 M1, M2
- 解代数方程并转为字节

结果（我的复现）

解出的两段试验性字符串：
- F1 bytes: b'_asdasfasqwe_dmqwo}'
- F2 bytes: b'BITs2CTF{isjna_cask'

完整 flag (正确拼接顺序):

BITs2CTF{isjna_cask_asdasfasqwe_dmqwo}

（也会产生另一个字符串顺序： b'_asdasfasqwe_dmqwo}BITs2CTF{isjna_cask'，这不是 flag 的正确形式。）

运行 / 验证

在本地运行：

```powershell
# 使用虚拟环境的 Python 解释器运行 solver
D:\Programming2\ctf\venv\Scripts\python.exe d:\Programming2\ctf\babyrsa\solve_babyrsa.py
```

你的脚本会打印 `F1 bytes` / `F2 bytes` 和两个 flag candidate，正确答案是 `BITs2CTF{isjna_cask_asdasfasqwe_dmqwo}`。

结论

利用 p,q 为相邻质数的弱点可以很容易分解 N（Fermat 风格或在 sqrt(N) 附近搜索）；之后使用代数恒等式从两个解密得到的明文 M1,M2 恢复 F1,F2，最终得到 flag。恭喜完成这题！
