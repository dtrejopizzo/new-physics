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
l=F(80,100)
P=n*l**8
Q=n*t**8
A=((t/l)**4-1)/2
B=((t+l)**2/(4*t*l))**4-1
def expbox(x):
    terms=[x**i/factorial(i) for i in range(81)]
    return 1/(sum(terms)+terms[-1]*x/(81-x)),1/sum(terms)
for R,m in [(200000,4),(150000,4),(100000,4),(50000,4),(20000,4),(10000,4),(1000,100),(100,1000),(40,2500),(20,5000),(10,10000)]:
    lo,hi=expbox(F(96,R))
    jump=F(24,m*R)
    b=F(2415,1000)*(jump+F(63,16)*F(5,1000)**2+F(8,100000))
    assert B+2*b<=1
    w=V/(1920+hi*P*V)
    assert 2*(1-b)/w>=hi*(V*(1-b)**2*(P+Q)+3*c*c*Q*(A*B+2*A*b+2*b*b))+1920*(1+A+jump*(t/l)**4)
    gain=lo*P*(2*w*(1-b)*v-w*w*(1920+hi*P*(V*(1-b)**2+3*c*c*b*b)))
    cost=s**4*P*C/128
    gap=gain-hi*cost/(1+hi*cost/V)-65*eps
    ctrl=gain-cost/(1+cost/V)-65*eps
    cap=eps+s**4*27*Q*hi/(128*(1-alpha)*v)
    print(R,m,gap*10**15//1,ctrl*10**15//1,-(-cap*10**9//1))
print("ideal ceiling ppb",-(-(eps+s**4*27*Q/(128*(1-alpha)*v))*10**9//1))
