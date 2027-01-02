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
base=g-ec-F(1,400)
G=base-gap
for d in range(1,9):
    m=F(99,100)*base*(1-F(d,1000))
    U=(V(92000,d,0,ec)+b2*(V(8000,d,m,ec)+(F(1,100)+gap)**2))/G**2+F(1,10**12)
    ratio=U/L
    up=-(-ratio.numerator*10**6//ratio.denominator)
    print('deadline',d,'ratio upper (millionths)',up)
    if d==3: assert up<990000
    if d==2: assert U>L
