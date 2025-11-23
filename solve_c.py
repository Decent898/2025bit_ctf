import socket

HOST = '127.0.0.1'
PORT = 45267  # 你的新端口

try:
    print(f"[*] 正在连接 {HOST}:{PORT} ...")
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    s.settimeout(5)  # 设置 5 秒超时，防止无限死等
    print("[+] 连接成功！正在尝试读取前 1024 字节数据...")
    
    # 尝试读取原始数据
    raw_data = s.recv(1024)
    
    if not raw_data:
        print("[-] 服务器已关闭连接（收到了空数据）。")
    else:
        print(f"[+] 收到数据 ({len(raw_data)} bytes):")
        print("-" * 40)
        print(raw_data.decode(errors='repr')) # 使用 repr 防止乱码毁坏终端
        print("-" * 40)
        
except socket.timeout:
    print("[-] 读取超时！连接建立了，但 5 秒内服务器没有发送任何数据。")
    print("    -> 请检查 WSRX 是否真正连上了远程容器。")
    print("    -> 请检查题目网页上的容器是否需要点‘延长’或‘重置’。")
except Exception as e:
    print(f"[-] 发生错误: {e}")
finally:
    s.close()