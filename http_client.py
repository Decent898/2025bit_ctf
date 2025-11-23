import requests

url = "http://127.0.0.1:42595/r0b0t.php"

# 构造请求头，伪造 IP 来源
headers = {
    'X-Forwarded-For': '127.0.0.1'
}

try:
    # 发送 GET 请求，带上伪造的头
    res = requests.get(url, headers=headers)
    print(res.text)
except Exception as e:
    print(e)