import sys, marshal, dis

if len(sys.argv) < 2:
    print('Usage: inspect_pyc.py <pycfile>')
    sys.exit(1)

fname = sys.argv[1]
with open(fname, 'rb') as f:
    data = f.read()

print('file size', len(data))
print('first 20 bytes', data[:20])

# Try typical .pyc header sizes (16 for py3.7+, 12 for older)
for header_size in (16, 12, 8, 4):
    try:
        code = marshal.loads(data[header_size:])
    except Exception as e:
        # print('failed header', header_size, e)
        continue
    print(f'OK with header size {header_size}')
    print('Top-level code object:')
    dis.dis(code)
    print('\nConstants:')
    for i, c in enumerate(code.co_consts):
        print(i, type(c), repr(c)[:200])
    break
else:
    print('Could not parse pyc')
