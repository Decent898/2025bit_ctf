pattern = [(4, '4bit'), (8, '8bit')]*4567
pos=0
known=set()
for k,label in pattern:
    if k==8:
        for b in range(pos, pos+4):
            known.add(b)
    pos += k
print('bits consumed total:', pos)
print('unique known bit positions:', len(known))
from collections import defaultdict
word_known = defaultdict(int)
for b in known:
    word = b//32
    bitpos = b%32
    word_known[word]+=1
from collections import Counter
print('distribution of known bits per word (first 2000):')
print(Counter([word_known[i] for i in range(2000)]))
print('first 50 counts:', [word_known[i] for i in range(50)])
