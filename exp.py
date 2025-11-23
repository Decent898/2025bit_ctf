import socket
import time

HOST = '127.0.0.1'
PORT = 47571


payload = r'''__asm__(".global main; main: mov $1, %rax; mov $1, %rdi; movabsq $0x0a646c72, %rsi; push %rsi; movabsq $0x6f57206f6c6c6548, %rsi; push %rsi; mov %rsp, %rsi; mov $12, %rdx; syscall; mov $60, %rax; xor %rdi, %rdi; syscall;");'''
try:
    print(f"[*] 正在连接 {HOST}:{PORT} ...")
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    print("[+] 连接成功！")

    # 接收欢迎语
    s.settimeout(2)
    try:
        print(s.recv(4096).decode(errors='ignore'))
    except:
        pass

    # 发送 Payload
    print("[*] 正在发送 Payload (输出 Hello World)...")
    s.sendall(payload.encode() + b'\n')

    # 等待结果
    print("[*] 等待服务器响应 Flag...")
    s.settimeout(5)
    while True:
        data = s.recv(4096)
        if not data: break
        print(data.decode(errors='ignore'), end='')

except Exception as e:
    print(f"\n[-] 发生错误: {e}")
finally:
    s.close()