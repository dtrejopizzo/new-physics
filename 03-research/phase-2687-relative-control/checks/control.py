from fractions import Fraction as F
b,g,q=F(1,10),F(995,1000),F(16,25)
miss,fp=F(1,1000),F(1,10000)
c=F(9999,10000)*(1-miss)
p=c*q
f=fp*(1-F(9999,10000)*q)/p
es=F(21,100000)+f*(1+b)
ec=F(4,10000)+2*f
b2=b*b
L=4/(100000*(1+b2/(4*(1-b2)))+2400/q)
def V(M,d,mu,t):
    H=1/((M+1)*c)+3/((M+1)*(M+2)*c*p)
    n=M-d-1
    W=M*(1-p)**d/((n+1)*(n+2)*c)*(1+3/((n+3)*p))+6/((M+1)*(M+2)*c*p)
    return (3+t*t-mu**2)*H+W+F(1,10**12)
assert 2*8000*(p-F(59,100))**2>38
assert 2*F(2,5)**38<F(1,10**12)
gap=F(18,10000)
assert F(1,590)+F(56,10**6)<gap
from math import isqrt
def upper(x):
    r=10**12
    return F(1+isqrt(x.numerator*r*r//x.denominator),r)
h=F(1,10000)
assert F(121,2*10**6)/p<h
print("u in hundredths of a radian; ratio upper in millionths for deadlines 3 through 8")
for k in (1,2,3,4,5,6,8,10):
    u=F(k,100)
    base=(g-ec-F(1,400))*(1-2*u*u)
    G=base-gap
    t=(ec+(F(1,10)+ec)*u)/(1-h*u)
    def bias(r):
        return (ec*u+2*u*(F(1,400)+ec)*r+h*u*r*r)/(1-h*u*r)
    row=[]
    for d in range(3,9):
        m=(base*F(99,100)-bias(1))*(1-F(d,1000))
        assert m>0 and G>0
        R=upper(V(8000,d,m,t)+(F(1,100)+gap+bias(1))**2)
        U=(V(92000,d,0,t)+(bias(b)+b*R)**2)/G**2+F(1,10**12)
        ratio=U/L
        row.append(-(-ratio.numerator*10**6//ratio.denominator))
    print(k,*row)
    if k==4:
        assert row[0]<=998726
        phi=F(8,100)
        assert b2*(phi-phi**3/6)**2>F(63,10**6)>L/q
    if k==6: assert row[2]<=997232 and row[1]>1000000
