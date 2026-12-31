from fractions import Fraction as F
from math import comb
def H(j):
    return F(8*j*j,27*18**3)/(1-F(j*j,18**2))**2
a,d=[F(94,100)*(H(j)+F(1,10**7))+F(6,100000) for j in (1,2)]
bias=(a+d+a*d)/F(835952,10**6)
b,m=1100,100
f=[comb(2*m,i) for i in range(2*m+1)]
Z=sum(x*x for x in f)
def overlap(k):
    return F(sum(x*y for x,y in zip(f,f[k:])),Z)
c=overlap(2)
V=F(sum((i-m)**2*x*x for i,x in enumerate(f)),Z)
assert V==F(m*m,4*m-1)
assert (b-1)*((1+overlap(4))/2-c*c)<c*c
assert 2*(83595-82500)**2>23*100000
risk=(1+V/b+1/c**2)/82500+bias**2+F(1,2**32)
assert risk<F(26,10**6)
print('bias',bias,'V',V,'c',c,'risk',risk)
for cap in [1,F(153,100)]:
    bound=4/(100000*(cap+F(5,1000))+2000)
    print('lower',bound,'ratio',bound/risk)
    assert bound>risk
    print(int(risk*10**9)+1,int(bound*10**9),int(bound/risk*1000))
