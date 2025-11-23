import random
r = random.Random(123456)
# Collect 10 full 32-bit outputs
words = [r.getrandbits(32) for _ in range(10)]
# Reset and collect a sequence of small getrandbits with same seed
r2 = random.Random(123456)
pattern = [4,8,4,8,16,1,3,11,12,32,5,4]
small = [(k, r2.getrandbits(k)) for k in pattern]
# After doing the small sequence produce next 10 32-bit words
more_words = [r2.getrandbits(32) for _ in range(10)]

print('first 10 words:')
for i,w in enumerate(words):
    print(i, format(w,'032b'))

print('\nsmall outputs:')
for k,v in small:
    print(k, format(v, '0{}b'.format(k)))

print('\nwords after small outputs:')
for i,w in enumerate(more_words):
    print(i, format(w,'032b'))
