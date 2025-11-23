import sys
import math
from fractions import Fraction

# 增加递归深度以防万一，尽管主要逻辑是迭代
sys.setrecursionlimit(2000)

def solve_axis_optimized(r, v, b1, b2, vb1, vb2, T_end):
    """
    针对单个维度(X或Y)计算最终位置
    所有参数建议传入 Fraction 类型以保证精度
    """
    # 1. 静态盒子处理 (Expansion = 0)
    # 注意: 题目保证 vb >= 0, 所以 sum=0 意味着 vb1=vb2=0
    V_exp = vb1 + vb2
    if V_exp == 0:
        width = b2 - b1
        if width <= 0: return r
        
        # 周期 2W
        cycle = 2 * width
        # 总位移 (绝对值)
        dist = abs(v) * T_end
        
        # 映射到 [0, 2W]
        # 计算相对起点的偏移
        if v > 0:
            start_rel = r - b1
            final_rel = (start_rel + dist) % cycle
        else:
            # 向左跑: 相当于在镜像世界向右跑
            # 距右边界距离
            start_rel = b2 - r
            final_rel = (start_rel + dist) % cycle
            # 这里的 final_rel 是距右边界的距离
        
        # 转换回坐标
        if v > 0:
            if final_rel <= width:
                return b1 + final_rel
            else:
                return b2 - (final_rel - width) # 即 b1 + (2W - final_rel)
        else:
            # 向左跑的逻辑
            if final_rel <= width:
                return b2 - final_rel
            else:
                return b1 + (final_rel - width)

    # 2. 动态盒子处理 (几何级数加速)
    t = Fraction(0)
    curr_r = r
    curr_v = v
    
    # 定义边界函数
    def get_L(time): return b1 - vb1 * time
    def get_R(time): return b2 + vb2 * time
    
    while t < T_end:
        # 当前时刻的边界
        L_t = get_L(t)
        R_t = get_R(t)
        Width_t = R_t - L_t
        
        # 计算下一次碰撞时间
        dt = float('inf')
        next_wall = None # 'L' or 'R'
        
        # 相对速度 (注意方向)
        # 撞右墙: 粒子速度 curr_v > vb2
        if curr_v > vb2:
            # dist = R_t - curr_r
            # rel_v = curr_v - vb2
            dt_R = (R_t - curr_r) / (curr_v - vb2)
            if dt_R < dt:
                dt = dt_R
                next_wall = 'R'
        
        # 撞左墙: 粒子速度 curr_v < -vb1 (即向左且比左墙快)
        if curr_v < -vb1:
            # dist = curr_r - L_t
            # rel_v_mag = |curr_v| - vb1 = -curr_v - vb1 = -(curr_v + vb1)
            # dt = dist / rel_v_mag
            dt_L = (curr_r - L_t) / -(curr_v + vb1)
            if dt_L < dt:
                dt = dt_L
                next_wall = 'L'
        
        # 检查是否在本次飞行中结束
        if dt == float('inf') or (t + dt) >= T_end:
            return curr_r + curr_v * (T_end - t)
        
        # --- 几何级数加速核心 ---
        # 如果我们刚好在墙上，并且准备去对面，我们可以尝试跳过多次往返
        # 条件: 必须刚完成一次碰撞 (或者初始就在墙上)，且接下来是完整的 L->R->L 或 R->L->R 周期
        # 简单起见，我们只在撞击后尝试加速
        
        can_accelerate = False
        # 计算当前周期的参数
        # 假设我们现在在 Left Wall (或刚撞完 L), 准备向 R 飞
        if next_wall == 'R' and curr_r == L_t: # 实际上由于浮点误差，用 next_wall 判断方向更准
             pass # 这里逻辑复杂，直接看下面通用逻辑
        
        # 只要 dt 很小相对于 T_end - t，且盒子在膨胀，我们就可以利用 GP 性质
        # 但为了代码鲁棒性，我们只模拟一步，更新状态，然后由下一轮循环处理
        # 除非次数真的很多。对于 V_exp > 0, 次数其实是对数级的，直接模拟通常不会 TLE
        # 除非 V_exp 极小 (例如 1) 而 v 极大 (10^9)。这时需要加速。
        
        # 执行一步模拟
        t += dt
        curr_r = get_R(t) if next_wall == 'R' else get_L(t)
        curr_v = -curr_v
        
        # --- 尝试跳跃 ---
        # 只有当处于墙边时才尝试计算周期
        remaining_time = T_end - t
        if remaining_time <= 0: return curr_r
        
        # 现在的状态：刚撞完墙，位置在 wall，速度指向对面
        # 计算一个完整周期 (例如 L -> R -> L) 的耗时和增长比
        
        # 定义相对速度分母
        # 往右飞的相对速度: v_pos_rel = |v| - vb2
        # 往左飞的相对速度: v_neg_rel = |v| - vb1
        abs_v = abs(curr_v)
        v_R_rel = abs_v - vb2
        v_L_rel = abs_v - vb1
        
        if v_R_rel <= 0 or v_L_rel <= 0:
            # 追不上墙了，直接飞到结束
            continue 
            
        # 当前宽度
        W_now = (get_R(t) - get_L(t))
        
        # 预测未来两个半程
        if curr_v > 0: # 准备 L -> R
            dt_1 = W_now / v_R_rel
            W_mid = W_now + V_exp * dt_1
            dt_2 = W_mid / v_L_rel
            W_next = W_mid + V_exp * dt_2
            current_cycle_time = dt_1 + dt_2
        else: # 准备 R -> L
            dt_1 = W_now / v_L_rel
            W_mid = W_now + V_exp * dt_1
            dt_2 = W_mid / v_R_rel
            W_next = W_mid + V_exp * dt_2
            current_cycle_time = dt_1 + dt_2
            
        # 计算增长比 Gamma
        # Gamma = W_next / W_now
        gamma = W_next / W_now
        
        # 如果周期时间远小于剩余时间，尝试跳跃
        if current_cycle_time * 2 < remaining_time:
            # 等比数列求和: Sum = T_cycle * (gamma^N - 1) / (gamma - 1)
            # 我们估算 N
            # 这是一个近似，因为 gamma 是分数。
            # 使用 float log 估算 N，然后少跳几步以保安全
            try:
                # T_rem approx T_first * gamma^(N-1) ? No, Sum formula.
                # Sum ~ T_first * gamma^N / (gamma-1).
                # gamma^N ~ Sum * (gamma-1) / T_first
                val = float(remaining_time * (gamma - 1) / current_cycle_time)
                if val > 1:
                    N = int(math.log(val, float(gamma)))
                    N = max(0, N - 2) # 安全余量
                    
                    if N > 0:
                        # 跳过 N 个周期
                        # 总耗时
                        time_skipped = current_cycle_time * (gamma**N - 1) / (gamma - 1)
                        t += time_skipped
                        
                        # 更新位置和速度? 
                        # 跳过的是完整周期，所以位置(在哪面墙)和速度方向不变
                        # 只是宽度变了，当前位置随墙移动
                        if curr_v > 0: # 原本在左墙
                            curr_r = get_L(t)
                        else: # 原本在右墙
                            curr_r = get_R(t)
    
    return curr_r

def solve():
    # 读取所有输入
    input_data = sys.stdin.read().split()
    if not input_data: return
    iterator = iter(input_data)
    
    try:
        T_str = next(iterator)
        T_cases = int(T_str)
        
        for _ in range(T_cases):
            # 读取参数并转为 Fraction
            rx = Fraction(next(iterator)); ry = Fraction(next(iterator)); rz = Fraction(next(iterator))
            vx = Fraction(next(iterator)); vy = Fraction(next(iterator)); vz = Fraction(next(iterator))
            
            x1 = Fraction(next(iterator)); x2 = Fraction(next(iterator))
            y1 = Fraction(next(iterator)); y2 = Fraction(next(iterator))
            z1 = Fraction(next(iterator)); z2 = Fraction(next(iterator))
            
            vx1 = Fraction(next(iterator)); vx2 = Fraction(next(iterator))
            vy1 = Fraction(next(iterator)); vy2 = Fraction(next(iterator))
            vz1 = Fraction(next(iterator)); vz2 = Fraction(next(iterator))
            
            # 1. Z轴: 必定汇聚
            # Time End
            T_end = (z2 - z1) / (vz1 + vz2)
            ans_z = z1 + vz1 * T_end
            
            # 2. X轴
            ans_x = solve_axis_optimized(rx, vx, x1, x2, vx1, vx2, T_end)
            
            # 3. Y轴
            ans_y = solve_axis_optimized(ry, vy, y1, y2, vy1, vy2, T_end)
            
            print(f"{float(ans_x):.9f} {float(ans_y):.9f} {float(ans_z):.9f}")
            
    except StopIteration:
        pass

if __name__ == '__main__':
    solve()