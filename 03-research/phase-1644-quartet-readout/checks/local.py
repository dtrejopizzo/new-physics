from fractions import Fraction as F
from math import factorial
n=25000
t=F(19,20)
g=F(726,3125)
r=(F(1,9*134**9)+F(1,2**80))*19/1249
defect=F(7,3)**9/sum(F(20**i,factorial(i)) for i in range(61))
print("defect upper ppb",-(-defect*10**9//1))
c=F(16,100)
s=c/20
alpha=c+7*s
C=15+(F(9,4)*c*c+F(73,4)*s*s)/(1-alpha**2)-g*(1-alpha)**2/(1+alpha)
V=15*s*s
v=V*(1-defect)
eps=16*n*r
from itertools import product
pairs=set()
for x in product(range(2),repeat=8):
    key=tuple(a^x[0] for a in x[1:])
    pairs.add((key,x[0]))
assert len(pairs)==256
def sign(L,R):
    return (-1)**sum(a*(1-b) for a,b in zip(L,R))
outer=(0,1,1,0)
d={}
for y in product(range(2),repeat=4):
    R=tuple(a^b for a,b in zip(outer,y))
    assert sign(outer,R)*sign([1-a for a in outer],[1-b for b in R])==(-1)**sum(y)
    i,j,k,m=y
    p,q=i+m,j+k
    d[p,q]=d.get((p,q),0)+1
assert all(d[p,q]==(1,2,1)[p]*(1,2,1)[q] for p,q in product(range(3),repeat=2))
print("code and signs OK")
for j in (80,90,95):
    l=F(j,100)
    P=n*l**8
    Q=n*t**8
    A=((t/l)**4-1)/2
    B=((t+l)**2/(4*t*l))**4-1
    L=(1-eps)*v*v/(v+s**4*P*C/128)
    k=V/(1920+V*P)
    for m in (0,10,15,20,25,30):
        e=F(21,16)*F(m,1000)**2+F(8,100000)
        b=F(2415,1000)*e
        assert B+2*b<=1
        # slope upper after dividing by k squared
        slack=2*(1-b)*(1920+V*P)-V*(1-b)**2*(P+Q)-1920*(1+A)-3*c*c*Q*(A*B+2*A*b+2*b*b)
        assert slack>=0
        J=V*(1-k*(1-b)*P)**2+3*c*c*(k*b*P)**2+1920*k*k*P+64*eps
        print(j,m,-(-e*10**9//1),-(-J*10**12//1),L*10**12//1,(L-J)*10**12//1)
from itertools import product
w=[x[0]*sum(x[1:]) for x in product(range(2),repeat=8)]
assert F(sum(a*a for a in w),256)-F(sum(w),256)**2==F(63,16)
assert 63*5**2<=21*10**2
print("parallel variance and 5 mrad transfer OK")
