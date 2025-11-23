# BITs2CTF 2025 — 题解仓库（复现与说明）

🎯 本仓库是 BITs2CTF 2025（暨第一届北京理工大学CTF新生赛）的一份题解合集，包含了比赛中若干道已解出的题目、复现脚本与 writeup。这里集中整理了运行方法、环境依赖、题解思路与安全建议，便于复现与学习。本人是计科学生，经验匮乏，单纯从题目本身做一些研究。

---

## 📚 重要参考资料（请放入仓库根目录）
- 友谊就是魔法 Writeup（`友谊就是魔法Writeup.pdf`）

> 提示：如果没有把上述 PDF 放到仓库根目录，请先放置，以便 README 中的参赛规则和 writeup 说明能一并存档。

---

## 🗂 仓库结构（摘录）
- `Are you crazy/` — 一道关于费马分解与 RSA 的题目（包含解题脚本与 writeup）。
- `babyrsa/` — RSA 题目 `encrypt.py` 与求解脚本 `solve_babyrsa.py`，另有 `WRITEUP.md`。
- `EasyAES/` — AES/随机数题（`attachment.py`）和复现/分析脚本。
- `Chacha20/` — 与 Chacha20 相关的反编译与分析代码。
- 其它：若干小题或练习脚本（`play_and_show_yourself/`、`play` 等）。

（实际目录以仓库当前内容为准）

---

## 🧰 环境准备（Windows / PowerShell 示例）
建议使用虚拟环境进行隔离：

```powershell
# 在仓库根目录下创建 venv（如果尚未创建）
python -m venv venv
# 激活虚拟环境
venv\Scripts\Activate.ps1
# 升级 pip
python -m pip install --upgrade pip
# 安装常见依赖（示例）
python -m pip install pycryptodome sympy requests
```

注意：不要混淆 `Crypto`（不总是 pycryptodome）与 `pycryptodome`，请使用 `pycryptodome`：

```powershell
# 推荐安装
python -m pip install pycryptodome
# 验证
python -c "from Crypto.Util.number import long_to_bytes; print('OK')"
```

---

## ⚙️ 复现各题：已解题目 & 运行方法
下面列出仓库中典型题目的简要说明与运行示例（假设虚拟环境已经激活）。

### 1) babyrsa
- 文件位置：`babyrsa/`
- 说明：题目把 flag 分为两半，生成 p,q 为顺序相邻质数（nextprime），N=p*q。加密后给出 N,m1,m2；利用 sqrt(N) 附近搜索分解 N，解密得到 M1=F1+F2 和 M2=F1^3+F2^3，使用代数恒等式解出 F1,F2。
- 运行：

```powershell
# 运行复现脚本
venv\Scripts\python.exe babyrsa\solve_babyrsa.py
```
- 结果：`BITs2CTF{isjna_cask_asdasfasqwe_dmqwo}`（请在你的环境中复现并核验）。

---

### 2) EasyAES
- 文件位置：`EasyAES/`（包含 `attachment.py`）
- 说明：攻击目标是随机数泄露 / MT19937 的位信息和 AES key 的恢复。该题展示如何从随机流与 mask/pow 操作中恢复密钥或缩小搜索空间。
- 运行：

```powershell
venv\Scripts\python.exe EasyAES\solve.py
```

> 注：`solve.py` 中含实验与分析脚本（多脚本），请按需要运行 `rng_test.py`、`pow_analysis.py` 等了解随机数泄漏格局。

---

### 3) Are you crazy
- 文件位置：`Are you crazy/`
- 说明：RSA 与“费马数分解”相关的题目，包含生成过程不完全均匀的质数，从而可以利用特定因子结构进行分解并恢复组成 flag 的两个数据块。
- 运行：相关脚本位于 `Are you crazy/`，请参照目录内的 `solve.py` 和辅助脚本。

---

### 4) Chacha20 / 其他
- 文件位置：`Chacha20/`、`play_and_show_yourself/` 等
- 说明：包含一些反编译、密码学与逆向题目的解法、反编译脚本与分析笔记。按目录中的脚本运行或查看 `*.py` 文件以复现。

---

## 📌 写题与文档风格（仓库规范）
- 每道题建议包含：
  - `solve_*.py` 或 `solve.py`（可直接运行的复现脚本）
  - `WRITEUP.md`：说明思路、关键点与复现步骤
  - 输入/输出样例或 `secret`/`input` 文件（如果题目给出）

- README 应包含：题目简介、运行环境、快速复现命令、复现例子或 flag

---

## 🔐 合规与安全提示
- 本仓库仅用于学习与复现 CTF 题目。执行远程利用应遵守所属平台规则与法律法规；不要在未授权的系统上尝试 RCE、写 shell 或执行恶意命令。
- 复现攻击样例请使用本地或授权的靶场环境。

---

## ✨ 后续工作（建议）


## 💬 参赛心得 — 计科生视角

作为计算机科学专业的学生，参加 BITs2CTF 2025 是一次高性价比的实践机会。通过这次比赛我把计算机专业课堂上的知识与实际问题结合起来，收获满满：

- 学到的技能：
  - Web 安全：从审计后端逻辑到构造 PoC，我学会了识别常见的输入验证缺陷、理解 PHP wrapper（例如 `php://filter`）的危险用法，以及如何把这些发现转化为可复现的利用步骤。
  - 逆向与反编译：以 `.pyc` 或二进制为对象进行反编译、阅读反编译代码并复原程序逻辑，提高了我从黑盒到白盒的推理能力。
  - 工程化思维：把单个思路拆解为信息收集、验证、脚本化三步，学会把复现过程写成可重用的脚本和 writeup，便于复盘与团队分享。

- 发现的短板：
  - 密码学（RSA、对称/流密码原理）理解还不够深入，依赖现成工具能解题但难以从数学层面把握要点。
  - 硬件/嵌入式相关知识基本空白（时序分析、寄存器/外设调试等），这类题目是未来需要补上的方向。

- 未来计划（切实可行）：
  1. 系统补密码学基础：先复习数论与模算术，再学 RSA、对称密钥和流密码的原理与常见漏洞；配合 CTF 题目练习巩固。
  2. 深入逆向与反编译：多做静态/动态逆向题，熟练使用 IDA/Ghidra/Decompiler 工具链并学习抗混淆手法。
  3. 硬件入门：从 ARM/嵌入式基础和常见调试工具（串口、JTAG）开始，逐步做实物板子练习。
  4. 持续输出：将解题脚本、复现步骤和 writeup 写成模板，方便复盘和团队知识传承。

CTF 是把理论变成“能做事”的最好途径。对本科阶段的我来说，这次比赛既是知识扩展，也是能力锻炼——我已经把它当成一个系统化学习路径的起点。希望把仓库里的解题脚本和 writeup 整理得更完整，便于后续复盘和教学使用。
