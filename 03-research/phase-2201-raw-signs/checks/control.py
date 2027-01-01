from fractions import Fraction as F
from math import comb
a=F(1,20)
R=1-a
N=100000
C=5
b=F(1,100)
def exp_bounds(x):
    assert 0<=x<1
    total=term=F(1)
    for j in range(1,7):
        term*=-x/j
        total+=term
    return total-term,total
Q=10**22
def power_bound(x,n,up):
    v=(x.numerator*Q+(x.denominator-1 if up else 0))//x.denominator
    y=Q
    while n:
        if n%2:y=(y*v+(Q-1 if up else 0))//Q
        n//=2
        v=(v*v+(Q-1 if up else 0))//Q
    return F(y,Q)
from math import isqrt
c=F(C,N)
f=1-R
g=1-2*b
def moment(j,up):
    w=R*exp_bounds(j*c)[int(up)]+f*exp_bounds(j*b*c)[int(up)]
    return power_bound(w,N,up)
mu=moment(1,False)
variance=moment(2,True)-mu**2
cov=F(isqrt(int(variance*a*(1-a)*Q**2))+1,Q)
ceiling=1-(1-a)*mu+cov
tv=F(11,5000000000)
t=F(99,100)**2*F(95,100)
w=F(1,200)
votes={0:F(1)}
base=(1-a)*exp_bounds(F(5,8))[1]**8
multi=N*c*c/2
tail=C*C/F(2*comb(N//4,2))
for k in range(1,10):
    votes={i:t*votes.get(i-1,0)+w*votes.get(i+1,0)+(1-t-w)*votes.get(i,0) for i in range(-k,k+1)}
    assert sum(votes.values())==1
    bounds=[]
    for j in range(1,k+1):
        wrong=sum(v for i,v in votes.items() if i<=-j)
        loss=sum(v for i,v in votes.items() if i<j)
        if 1-c-4*loss<F(3,4):continue
        # No fewer than N/2 usable frozen pairs except with probability exp(-N/8).
        shortage=F(1,10**12)
        assert 2**40>10**12 and N//8>40
        scale=a/(a+4*N*wrong+tv)
        decisive=R*g*c*exp_bounds(c)[0]*(1-2*loss)
        fail=C*(2*b+g*(2*R+4*f)*loss)*power_bound(1-decisive,N-1,True)
        power=scale*(1-base-fail-multi-tail-shortage-6*N*wrong-tv)
        bounds.append((power,j,loss,wrong))
    if not bounds:continue
    power,j,loss,wrong=max(bounds)
    print(k,j,'power floor millionths',(power*10**6)//1,'miss upper ppb',int(loss*10**9)+1,'wrong upper per trillion',int(wrong*10**12)+1)
    if power>ceiling:break
print('visible ceiling millionths',int(ceiling*10**6)+1,'pointers',6*N*k)
assert power>ceiling
