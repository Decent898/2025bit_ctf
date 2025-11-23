pattern = [4,8]*4567
pos = 0
byte_positions = []
for k in pattern[:4567*2]:
    if k==8:
        byte_positions.append((pos, pos+7))
    pos += k

from collections import defaultdict
w_stats = defaultdict(int)
for start,end in byte_positions:
    w1 = start // 32
    w2 = end // 32
    w_stats[w1]+=1
    if w2!=w1:
        w_stats[w2]+=1

from collections import Counter
counts = [w_stats[i] for i in range(2000)]
print('counts distribution for first 2000 words:', Counter(counts))
full_words = sum(1 for i in range(2000) if w_stats[i]>=4)
print('In first 2000 words, full word count >=4:', full_words)
print('first 100 counts:', [w_stats[i] for i in range(100)])
