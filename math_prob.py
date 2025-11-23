def solve():
    # 从方程推导出的值
    d = 673893
    e = 605115
    f = 457801
    a = 678737
    b = 869485
    c = 917415
    
    # 验证方程
    print(f"Check 1: {(a + b) % 0xE8329 == 597141}")
    print(f"Check 2: {(a - b) + 2 * c == 1644082}")
    print(f"Check 3: {(4 * f) ^ d == 1161537}")
    print(f"Check 4: {5 * (d - e) == 343890}")
    print(f"Check 5: {a + f == 1136538}")
    print(f"Check 6: {3 * d - (d - e) == 1952901}")

    # 生成 Flag
    flag = "BITs2CTF{%x%x%x%x%x%x}" % (a, b, c, d, e, f)
    print(f"\nFlag: {flag}")

solve()