from fractions import Fraction as F
from math import factorial
L=F(3,100)
r=F(13,10000)
H=F(5947,1000)
assert (L-4*r/3)*H**2<1<(L-4*r/3)*36
A=F(4111,1000)
D=A*2*L-F(9984,10000)/A
overlap=F(4109,1000)*H*(L-r)-6*D-A*6/r*F(94,100000)**2-F(1,9999)
print("overlap lower millionths",int(overlap*10**6))
assert F(4109,1000)**2*F(592,10000)<1
def weights(n,p):
    a=p.numerator
    b=p.denominator-a
    k=(n+1)*a//(a+b)
    lo=[0]*(n+1)
    hi=lo.copy()
    lo[k]=hi[k]=10**40
    for i in range(k,n):
        u,v=(n-i)*a,(i+1)*b
        lo[i+1]=lo[i]*u//v
        hi[i+1]=(hi[i]*u+v-1)//v
    for i in range(k,0,-1):
        u,v=i*b,(n-i+1)*a
        lo[i-1]=lo[i]*u//v
        hi[i-1]=(hi[i]*u+v-1)//v
    return lo,hi
a,b=weights(20400,F(4,5))
short=F(sum(b[:16000]),sum(a))
print("shortage upper billionths",int(short*10**9)+1)
z=F(661,100000)
assert overlap>100*z
for eta in [F(4,5),F(9,10),F(91,100),F(92,100)]:
    a,b=weights(39800,eta*(1+z)/2)
    c,d=weights(39800,eta*(1-z)/2)
    tail=hits=0
    for u,v in zip(b,d):
        hits+=u
        tail+=hits*v
    risk=2*F(tail,sum(a)*sum(c))
    total=short+risk+F(4839+1089+917,10**6)
    print(eta,int(risk*10**6)+1,int(total*10**6)+1)
    if eta>=F(9,10): assert total<F(1,10)
