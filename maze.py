import sys
sys.setrecursionlimit(3000)

ROWS = 6; COLS = 36; TARGET_STEPS = 28 # 目标步长改为 28
START_POS = (0, 0)

# 包含 (0, 0) 的所有 28 个通路坐标
PATH_COORDS_ALL = {
    (0, 0), (0, 4), (0, 7), (0, 11), (0, 17), (0, 20), (0, 26), 
    (1, 9), (1, 13), (1, 20), (1, 23), (1, 33), 
    (2, 10), (2, 15), (2, 18), (2, 23), (2, 32), 
    (3, 8), (3, 9), (3, 10), (3, 23), (3, 25), (3, 32), 
    (4, 8), (4, 23), (4, 32), 
    (5, 28), (5, 35)
}
assert len(PATH_COORDS_ALL) == 28

# 迷宫初始状态 (所有通路单元格初始值为 1)
MAZE = [[0] * COLS for _ in range(ROWS)]
for r, c in PATH_COORDS_ALL:
    MAZE[r][c] = 1 

# 移动指令映射 (与之前相同)
MOVE_MAP = {
    'A': (1, -7), 'B': (1, -6), 'C': (1, -5), 'D': (1, -1), 'F': (1, 1), 'G': (1, 5), 'H': (1, 6), 'I': (1, 7),
    'J': (0, -7), 'K': (0, -6), 'L': (0, -5), 'M': (0, -1), 'N': (0, 1), 'O': (0, 5), 'P': (0, 6), 'Q': (0, 7),
    'R': (-1, -7), 'S': (-1, -6), 'T': (-1, -5), 'U': (-1, -1), 'W': (-1, 1), 'X': (-1, 5), 'Y': (-1, 6), 'Z': (-1, 7),
}

def dfs_solve(current_pos, visited_count, path, visited_maze):
    if visited_count == TARGET_STEPS:
        # 找到访问所有 28 个点的路径
        # 实际 Flag 只需要前 27 个指令
        solution_path = path[:27]
        print("-" * 50)
        print(f"🎉 找到 28 步路径！Flag 指令部分 (前 27 个): {solution_path}")
        print(f"🎉 最终 Flag: BITs2CTF{{{solution_path}}}")
        print("-" * 50)
        return True

    if len(path) >= TARGET_STEPS:
        return False
        
    for cmd in MOVE_MAP:
        dr, dc = MOVE_MAP[cmd]
        next_r = current_pos[0] + dr
        next_c = current_pos[1] + dc
        
        # 边界检查
        if not (0 <= next_r < ROWS and 0 <= next_c < COLS):
            continue
            
        # 通路检查 (目标点必须是 1)
        if visited_maze[next_r][next_c] != 1:
            continue
            
        # --- 执行移动 ---
        new_maze = [row[:] for row in visited_maze]
        new_maze[next_r][next_c] = 0 # 标记为已访问 (清零)
        
        if dfs_solve(
            (next_r, next_c), 
            visited_count + 1, 
            path + cmd, 
            new_maze
        ):
            return True
            
    return False

# 初始状态：
# 搜索从 (0, 0) 开始，且 (0, 0) 已经被标记为第一个访问点。
print(f"开始 DFS 搜索，目标步长 {TARGET_STEPS} (访问所有 28 个点)...")

INITIAL_MAZE = [row[:] for row in MAZE]
INITIAL_MAZE[START_POS[0]][START_POS[1]] = 0 # 起点 (0, 0) 算作已访问的第 1 个点

if not dfs_solve(START_POS, 1, "", INITIAL_MAZE): # 从第 1 步开始计数
    print("\n[!] 修正模型下未找到满足所有约束的 28 步路径。")