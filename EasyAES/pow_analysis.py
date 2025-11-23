from collections import Counter
N=4567
m = {}
for r4 in range(16):
    cnt = Counter()
    for i in range(N):
        val = pow(r4, 2*i, 17) & 0xf
        cnt[val]+=1
    m[r4]=cnt

for r4 in sorted(m.keys()):
    print(r4, sorted(m[r4].items()))
