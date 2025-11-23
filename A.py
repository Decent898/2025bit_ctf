import sys

def solve():
    # 读取所有输入
    input_data = sys.stdin.read().split()
    
    if not input_data:
        return

    # 解析输入 n
    n = int(input_data[0])
    
    # 解析血量数组 a
    a = []
    for x in input_data[1:]:
        a.append(int(x))
    
    # 1. 贪心策略：按照血量从小到大排序
    # 机器人总是优先攻击血量最低的，这等同于处理排序后的数组
    a.sort()
    
    total_damage = 0
    
    # 2. 遍历每一只鸟，计算它存活期间造成的总伤害
    for i in range(n):
        hp = a[i]
        
        # 当前场上剩余的鸟的数量 (包括正在被打的这一只)
        birds_alive = n - i
        
        # 计算杀死这只鸟需要的攻击次数 (向上取整)
        # ceil(hp / 3) 等同于 (hp + 2) // 3
        hits_needed = (hp + 2) // 3
        
        # 伤害计算公式：
        # 前 (hits_needed - 1) 回合：当前鸟没死，所有 birds_alive 只鸟都造成伤害
        # 最后 1 回合：当前鸟先死，只有 (birds_alive - 1) 只鸟造成伤害
        # damage = (hits_needed - 1) * birds_alive + (birds_alive - 1)
        # 化简为:
        damage_from_phase = hits_needed * birds_alive - 1
        
        total_damage += damage_from_phase
        
    print(total_damage)

if __name__ == '__main__':
    solve()