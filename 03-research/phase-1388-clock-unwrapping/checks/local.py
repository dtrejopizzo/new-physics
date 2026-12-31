from math import comb
count=0
for u in range(-32,33):
    for d in range(-8,9):
        for e in range(-4,5):
            a=u+d+e
            offset=(a+32)//64
            assert abs(offset)<=int(abs(u)>=16)
            for step in range(-8,9):
                for err in range(-4,5):
                    assert abs(step+err-e)<32
                    count+=1
for k in range(1,65):
    assert sum((j-k)**2*comb(2*k,j) for j in range(2*k+1))*2==k*4**k
print(count,'lift transitions and 64 variance identities')
