import sys

def solve():
    # 读取所有输入
    input_data = sys.stdin.read().split()
    
    if not input_data:
        return

    s = input_data[0]
    m = int(input_data[1])
    
    # 预处理字符串 s，将其分为 'Q' (代表需要展开的q) 和 'S' (代表普通的字符串片段)
    # 这样做是为了加速遍历，避免每次查询都逐个字符处理
    segments = []
    temp_str = []
    
    for char in s:
        if char == 'q':
            if temp_str:
                segments.append(('S', "".join(temp_str)))
                temp_str = []
            segments.append(('Q', 0))
        else:
            temp_str.append(char)
    if temp_str:
        segments.append(('S', "".join(temp_str)))

    # 处理查询
    iterator = iter(input_data)
    next(iterator) # skip s
    next(iterator) # skip m
    
    results = []
    
    # 一次读取所有查询参数
    queries = []
    try:
        while True:
            k = int(next(iterator))
            x = int(next(iterator))
            queries.append((k, x))
    except StopIteration:
        pass
        
    for k, x in queries:
        # 计算单个 'q' 经过 k 次操作后的长度
        # 公式是 2^(k+1) - 1
        # 因为 x 最大是 10^9，如果 k >= 30，长度已经超过 x，无需计算准确值
        if k >= 30:
            q_len = 2000000000 # 一个大于 10^9 的数即可
        else:
            q_len = (1 << (k + 1)) - 1
            
        ans = '0' # 默认为越界
        
        for type, val in segments:
            length = 0
            if type == 'S':
                length = len(val)
                if x <= length:
                    ans = val[x-1]
                    break # 找到了
            else: # type == 'Q'
                length = q_len
                if x <= length:
                    # 落在 'q' 的展开范围内
                    # 奇数为 q, 偶数为 w
                    if x % 2 != 0:
                        ans = 'q'
                    else:
                        ans = 'w'
                    break # 找到了
            
            # 如果没找到，减去当前段的长度，继续向后找
            x -= length
            
        results.append(ans)

    # 题目要求输出一行字符串
    print("".join(results))

if __name__ == '__main__':
    solve()