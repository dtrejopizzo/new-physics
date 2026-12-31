from fractions import Fraction as F
from math import factorial,isqrt
def root(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
def up(x):
    return -(-x*10**12//1)
def expl(x):
    return sum(x**k/factorial(k) for k in range(86))
N=100000
n=N//2
B=32
M=N-B
first=sorted(list(range(0,M,2))+[1+3000*j for j in range(0,B,2)])
second=sorted(list(range(1,M,2))+[3000*j for j in range(1,B,2)])
slots=first+[M+t for t in second]
assert len(first)==len(second)==n and max(b-a for a,b in zip(slots,slots[1:]))<=3
assert len(slots)==N and all(a<b for a,b in zip(slots,slots[1:]))
seen=set()
returns=[]
for i,t in enumerate(slots):
    if t%M in seen:
        returns.append(i)
    seen.add(t%M)
assert len(returns)==B and min(returns)==n and max(returns)<N-1
assert min(b-a for a,b in zip(returns,returns[1:]))>=1500
cap=F(8,5)
mode=F(24,100)**8/factorial(8)
D=2*N*cap*mode+4*(16*(M-1)+1)/expl(F(28))
change=16*(F(1,N)+F(1,M))
res=(F(1,10**11)+F(1,50)+cap*(F(3,800)*change+mode))**2
h=res/40
q=F(1,40)
chi=2*M*h*h/(q*(1-q))
assert chi<1
Q=root(chi/(1-chi))/2
pi=F(314,100)
L=F(165,128)**2/F(499,192)
H=F(1741,1000)/(2*pi)+F(1,300)
off=2*L*(F(1,22)+F(20,3)/(2*pi*11*9))
assert H+off<F(1,2)
b=F(20,3)*(L/(2*pi*9))**2/(F(1,2)-H-off)
w=q+F(19,20)*b
x=4*M*F(445811,10**9)**2+4*B*w*w+N*F(1,2000)**2
assert x<1
assert expl(-x)>0
cos=root((1/expl(-x)-1)/2)
sep=2-2*cos-4*(Q+D)
p=2*h
cut=F(145,1000)
rms=16*root(p*p+p/n)/cut+2*root(F(2,10**9))+8*root((2*q*B)**2+2*q*B)/(cut*n)
joint=(root(F(7621357,10**9))+rms)**2+4*D
print('calls grid returns elapsed pitches',N,M,B,slots[-1]+1)
for key,z in [('D',D),('Q',Q),('conditional bias',b),('return shift',w),('cosine',cos),('joint risk',joint)]:
    print(key,'upper trillionths',up(z))
print('separate risk lower trillionths',-up(-sep))
assert joint<F(1,100) and sep>1
