from fractions import Fraction as F
# modes b0,b1,d0,d1. Ordered occupations with a single electron per rail.
def flip(word,rail):
    i,j=rail,rail+2
    if word>>j&1:
        i,j=j,i
    if not (word>>i&1) or word>>j&1:
        return 0,0,0
    smaller=lambda w,k:bin(w&((1<<k)-1)).count('1')
    v=word^(1<<i)
    return v^(1<<j),(-1)**(smaller(word,i)+smaller(v,j)),1 if j>i else -1
for word in range(16):
    v,s,phase=flip(word,0)
    u,t,_=flip(v,1)
    if word in (3,12):
        assert (u,s*t,phase)==(15-word,1,1 if word==3 else -1)
    else:
        assert u not in (3,12)
for j in range(90,101):
    for k in range(90,101):
        a,b=F(j,100),F(k,100)
        assert a*b/3>=F(27,100)
        assert a*b>F(2,3)
n,m,l=40000,40000,20000
risk=2*(F(4,n)+F(4,m)+F(1,l)+F(2,m))/F(27,100)**2
print('16 words, 121 capture pairs; disk risk upper',risk)
assert risk<F(83,10000)
