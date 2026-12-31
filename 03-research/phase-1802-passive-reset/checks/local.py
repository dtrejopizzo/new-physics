from fractions import Fraction as F
from math import comb, factorial as fac
N=100000
D=16
# Raw moments of a centered discrete uniform, then the shifted sum.
S=[]
for k in range(D+1):
    S.append((N**(k+1)-sum(comb(k+1,j)*S[j] for j in range(k)))//(k+1))
U=[F(sum(comb(k,j)*2**j*(1-N)**(k-j)*S[j] for j in range(k+1)),N**(k+1)) for k in range(D+1)]
M=[17**k for k in range(D+1)]
for _ in range(16):
    M=[sum(comb(k,j)*U[j]*M[k-j] for j in range(k+1)) for k in range(D+1)]
assert M[0]==1 and M[1]==17
def apply(a):
    w=[F(0)]*(len(a)+2)
    for j,v in enumerate(a):
        w[j+1]+=6*v
        w[j+2]-=6*v
    b=[F(0)]*(len(w)+D+4)
    for j,v in enumerate(w):
        if not v:
            continue
        for k in range(0,D+1,2):
            h=6*v*(-1)**(k//2)*M[k]*fac(j)/(50**k*fac(j+k+1))
            b[j+k+3]+=h/(j+k+3)
            b[j+k+4]-=h/(j+k+4)
    return b
a=[F(1)]
coef=[F(1)]
for _ in range(12):
    a=apply(a)
    coef.append(sum(a))
def amplitude(x):
    return sum(v*(-x*x)**j for j,v in enumerate(coef))
A=F(15769219953,10**10)
cap=F(8,5)
kerr=F(33,50)**18/fac(18)
series=sum(cap**(2*j)*j*(1+kerr)**(j-1)/fac(2*j) for j in range(1,13))*kerr
tail=2*cap**26/fac(26)
single=abs(amplitude(A))+series+tail
leak=F(4,25)**8/fac(8)
pulse=F(1,2*10**9)
per=pulse+cap*leak+2*(single+cap*leak)
distance=2*N*per
def up(x):
    return -(-x*10**12//1)
assert sum(F(7**j,fac(j)) for j in range(22))>1000
print('sites both chains',4*(16*(N-1)+1),'contact pulses',2*N)
for key,x in [('single',single),('mode',leak),('per pulse',per),('train TV',distance)]:
    print(key,'upper trillionths',up(x))
joint=F(7785212,10**9)+4*distance
sep=F(1050541637,10**9)-4*distance
print('joint upper ppb',-(-joint*10**9//1),'separate lower ppb',int(sep*10**9))
assert single<F(1,10**11) and joint<F(1,100) and sep>1
