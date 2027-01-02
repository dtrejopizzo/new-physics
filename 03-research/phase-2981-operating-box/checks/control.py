from fractions import Fraction as Q
from math import factorial,comb
pi=Q(314159265359,10**11)
def atan(n):
    return sum((-1)**i*Q(1,(2*i+1)*n**(2*i+1)) for i in range(14))
assert abs(16*atan(5)-4*atan(239)-pi)+Q(20,5**29)<Q(1,10**10)
assert Q(2**16,factorial(17))+Q(1,10**10)<Q(1,10**8)
def below(w,t):
    a=[[w*(-1)**(i+j)*(pi*w/2)**(2*i+2*j)/factorial(2*i+2*j+1)*comb(2*i+2*j,2*i)
        if i+j<8 else Q(0) for j in range(8)] for i in range(8)]
    g=[[Q(1,2*i+2*j+1) for j in range(8)] for i in range(8)]
    def mul(a,b):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    h=[[t*x-y for x,y in zip(row,line)] for row,line in zip(g,mul(g,mul(a,g)))]
    for i in range(8):
        if h[i][i]<=0:return False
        for j in range(i+1,8):
            v=h[j][i]/h[i][i]
            for k in range(i+1,8):h[j][k]-=v*h[i][k]
    return True
l,r=400000,600000
while r-l>1:
    m=(l+r)//2
    if below(Q(m,10**6),Q(1,2)): l=m
    else: r=m
print(l,r)
unit=Q(1,10**6)
lo,hi=540200*unit,540220*unit
assert below(lo,Q(1,2)-7*unit)
assert not below(hi,Q(1,2)+7*unit)
assert not below(hi,Q(1,2)+6*unit)
assert below(hi,Q(1,2)+10*unit)
assert not below(lo,Q(1,2)-10*unit)
tail=Q(88,100)
edge=4*hi*4*unit
assert edge<tail*min(2*Q(699,100)*unit,14*unit)
residual=2*Q(1001,100)*unit+hi*30*unit+edge
assert residual<45*unit
# Direct-data discrimination: gamma=0 versus .0002
for lines in (1,2):
    v=(200*unit)**lines
    x=100000*v*v
    assert x<1
    assert x/(1-x)<(Q(64,1000) if lines==1 else Q(13,10**6))**2
    print('lines',lines,'necessary N for 95 percent success exceeds',int(Q(1,2)/(v*v)))
print('uniform overlap <=',residual,'edge <=',edge)
