from fractions import Fraction as F
from math import factorial
from functools import lru_cache
M=1000
D=10**22
L=1040
@lru_cache(None)
def exp4(i):
    x=F(4*abs(i),M)
    a=sum(x**k/factorial(k) for k in range(65))
    assert 2*x**65/factorial(65)<F(1,D)
    return int(a*D) if i>=0 else int(D/a)
# basis y exp(4t) + u (1-exp(4t)), signed outward coordinate
def gram(i,sign):
    t=F(i,M)
    v=F(exp4(sign*i)-D,4*sign*D)
    w=F(exp4(2*sign*i)-D,8*sign*D)
    return w,v-w,t-2*v+w
def schur(A,B,C):
    return A-B*B/C if C>0 else -10**10
def margin(i,sign,R):
    pad=F(R+1,10**18)
    a,b,c=[R*x-(R+1)*y for x,y in zip(gram(L,sign),gram(i,sign))]
    assert c>pad
    return schur(a-pad,b,c-pad)
for R in [50]:
    if all(margin(i+1,1,R)+margin(1020-i,-1,R)>0 for i in range(1020)):
        print('one switch ratio',R)
        break
else:raise ArithmeticError
for i in (100,500):
    for sign in (-1,1):
        a,b,c=gram(i,sign)
        pad=F(1,10**18)
        assert c>pad and schur(a-pad,b,c-pad)>F(1,50)
s=12*F(1,100)**2/100+576*F(1,100)**3/100
assert 2*(F(56,1000)+2*s)<F(113,1000)
assert F(2491,10000)<F(5,10)**2
assert (F(5,10)+2*s)**2<F(501,1000)**2*(1-F(288,10**8))
G=F(15,10000)
assert F(708,100)**2>R
tv=F(4,5)*(F(113,1000)*R+2*F(501,1000)*F(708,100)+1)*G
assert F(48,100)**2/(1-F(168,1000)**2)<F(238,1000)
assert F(32,100)**2/(1-F(752,1000)**2)<F(238,1000)
risk=1/((F(22,7)/F(35,100))**2+100000*F(238,1000)*tv)
print('TV upper, risk lower in billionths',int(tv*10**9)+1,int(risk*10**9))
assert risk>F(2028031,10**9)
assert 1-F(1,1)/sum(F(2,5)**i/factorial(i) for i in range(16))<F(33,100)
assert F(10**22,exp4(100)+2)>F(67,100)
assert F(exp4(-120)+2,D)<F(62,100)
assert 8*(F(1,10)*F(33,100)**2+F(62,800))<F(79,100)
