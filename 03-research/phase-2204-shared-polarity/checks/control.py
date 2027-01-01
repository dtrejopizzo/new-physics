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
t=F(99,100)**3*F(95,100)
w=F(1,200)
k=8
def errors(j):
    dist={0:F(1)}
    for i in range(j+4):
        out={}
        for x,m in dist.items():
            for step,p in ((1,t),(-1,w),(0,1-t-w)):
                y=x if abs(x)==100 else x+step
                if i+1==j and abs(y)==j:y=100 if y>0 else -100
                out[y]=out.get(y,0)+m*p
        dist=out
    assert sum(dist.values())==1
    return sum(m for x,m in dist.items() if x<j),sum(m for x,m in dist.items() if x<=-j)
u,v=errors(4)
U,V=errors(3)
# A flagged pre-read erasure of each X register with probability <= .01.
U+=F(1,100)
avg=(2+2*R)*(4+4*(1-t**4))+2*(3+4*(1-t**3))+6*k*c
cap=F(281,10)
assert avg<cap and 2*N*(cap-avg)**2/(6*k)**2>10
assert F(27,10)**10>20000
over=F(1,20000)
p=F(5,10**9)
h=F(1,10**7)
alpha=a-4*N*v-tv-N*p
assert f*f<alpha<a
s=R*g*c*exp_bounds(c)[0]*(1-2*u-p)
other=power_bound(1-s,N-1,True)
exception=C*(2*b+g*(R*(2*u+p)+f*(2*u+2*U)))*other
wrong=N*(4*v+2*V+h)*other
attenuation=(1-alpha/f)*other
multi=N*c*c/2
tail=C*C/F(2*comb(N//4,2))
assert 1-c-2*u-2*U>F(3,4)
base=(1-alpha)*exp_bounds(F(5,8))[1]**8
power=1-base-exception-wrong-attenuation-multi-tail-F(1,10**12)-over-tv
print('erased, abstain or wrong ceiling ppb',int(u*10**9)+1,int(U*10**9)+1)
print('wrong ceiling per trillion',int(v*10**12)+1,int(V*10**12)+1)
print('mean upper thousandths',int(avg*1000)+1,'hard cap',cap*N)
print('power lower and visible upper millionths',int(power*10**6),int(ceiling*10**6)+1)
assert power>ceiling

from itertools import product,combinations
def syn(x):
    a,b,c,d,e,f=x
    return a^c,b^d,c^d^e^f
groups={z:[] for z in product(range(2),repeat=3)}
for x in product(range(2),repeat=6):groups[syn(x)].append(x)
assert all(len(v)==8 for v in groups.values())
def profile(rows):
    return [sum((x[i],x[j])==z for x in rows)
            for i,j in combinations(range(6),2) for z in product(range(2),repeat=2)]
assert profile(groups[0,0,0])==profile(groups[0,0,1])
print('cosets',len(groups),'kernel',len(groups[0,0,0]))
for r in [p,h]:
    lo,hi=0,10**9
    while hi-lo>1:
        mid=(lo+hi)//2
        if power_bound(1-r,mid,True)<=a:hi=mid
        else:lo=mid
    assert power_bound(1-r,lo,False)>a
    print('fault',r,'individual zero-event controls',hi)
