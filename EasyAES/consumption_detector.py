import random
seed=123456
r1=random.Random(seed)
words=[r1.getrandbits(32) for _ in range(20)]

r2=random.Random(seed)
pattern=[4,8,4,8,16,1,3,11,12,32,5,4]
small=[r2.getrandbits(k) for k in pattern]

# helpers
def bits_of_words(words, mode='msb'):
    if mode=='msb':
        return ''.join(format(w,'032b') for w in words)
    else:
        return ''.join(format(w,'032b')[::-1] for w in words)

stream_msb = bits_of_words(words,'msb')
stream_lsb = bits_of_words(words,'lsb')

# extract bits according to pattern
def extract_from_stream(stream, pattern):
    pos=0
    outs=[]
    for k in pattern:
        outs.append(stream[pos:pos+k])
        pos+=k
    return outs

outs_msb = extract_from_stream(stream_msb, pattern)
outs_lsb = extract_from_stream(stream_lsb, pattern)

print('words:')
for i,w in enumerate(words[:10]):
    print(i, format(w,'032b'))

print('\nsmall ints:')
for k,v in zip(pattern, small):
    print(k, format(v, '0{}b'.format(k)))

print('\nmsb extracted:')
for o in outs_msb:
    print(o)

print('\nlsb extracted')
for o in outs_lsb:
    print(o)

# Also check grouping per-byte within words (both big and little endian)
print('\nCheck groups of bytes in words (big-endian bytes):')
for w in words[:4]:
    b = w.to_bytes(4,'big')
    print([format(x,'08b') for x in b])

print('\nCheck groups of bytes (little-endian bytes):')
for w in words[:4]:
    b = w.to_bytes(4,'little')
    print([format(x,'08b') for x in b])
