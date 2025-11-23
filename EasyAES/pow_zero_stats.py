N=4567
s=0
for r4 in range(16):
    cnt=0
    for i in range(N):
        if (pow(r4,2*i,17)&0xf)==0:
            cnt+=1
    print(r4,cnt)
    s+=cnt
print('avg zeros per r4 pos', s/16)
print('expected zeros total if r4 random per pos', s/16)
