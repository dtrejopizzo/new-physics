from fractions import Fraction as F
from math import isqrt

def root(x):
    n=10**10
    return F(isqrt(int(x*n*n))+1,n)
def up(x):
    return -(-x*10**6//1)
n=100000
M=sum((h-h%2)*(h-h%2-2)*(1+(h<n)) for h in range(1,n+1))
m=(3*n*n+1)//4
print("ordered",M)
for l,h in [(105,110),(100,110),(95,110),(75,80),(70,80)]:
    p=F(l,1000)**2
    g=F(h,l)**2
    v=16*g/p
    w=g/p
    rho=(F(4*l*h,(l+h)**2))**4
    def variance(s):
        return (5*m*g**6*v*s**3+24*n*g**4*v**2*s**2+16*g**2*v**3*s+2*v**4)/M
    sd=root((16*m*g**6*w+72*n*g**4*w**2+96*g**2*w**3+8*w**4)/M)
    table=[]
    for j in range(401):
        s=F(j,200)
        err=root(variance(s))+s*s*(sd+1-rho)
        table.append((s,err))
    candidates=[]
    for k in range(10,41):
        t=F(k,20)
        worst=F(0)
        for j in range(1,401):
            lo=table[j-1][0]
            s,e=table[j]
            if s<=t:
                u=max(lo,min(s,t/2))
                cost=(e/t+u-u*u/t)**2
            else:
                cost=5*e*e/(4*lo**2)
            worst=max(worst,cost)
        candidates.append((worst+F(16,10**9),k))
    cost,k=min(candidates)
    print(l,h,"tau/20",k,"sd micro",up(sd),"risk micro",up(cost))
    for weight in (F(0),F(1,2),F(1)):
        vals=[]
        for j in range(401):
            s=F(j,200)
            vals.append((s,root(variance(s))+s*s*weight*sd*g**4/((1-weight)*(1+g**4)/2+weight*g**4)))
        best=[]
        for k in range(1,51):
            c=F(k,100)
            # deterministic denominator (1-weight)*mid + weight*E D
            mid=(1+g**4)/2
            floor=(1-weight)*mid+weight
            rmin=rho/floor
            rmax=g**4/((1-weight)*mid+weight*g**4)
            a=1-2*c
            worst=F(0)
            for j in range(1,401):
                lo=vals[j-1][0]
                s,e=vals[j]
                bias=max(abs(a+c*rmin*lo**2-s),abs(a+c*rmax*s**2-lo))
                # L2 error via triangle
                worst=max(worst,root(a*a+bias*bias)+c*e/floor)
            best.append((worst**2+F(16,10**9),k))
        cost,k=min(best)
        print("weight",weight,"c/100",k,"risk micro",up(cost))
    best=[]
    for k in range(1,51):
        c=F(k,100)
        mid=(1+g**4)/2
        a=1-2*c
        worst=F(0)
        for j in range(1,401):
            lo=F(j-1,200)
            s=F(j,200)
            bias=max(abs(a+c*lo**2/mid-s),abs(a+c*g**4*s**2/mid-lo))
            worst=max(worst,a*a+bias*bias+c*c*variance(s)/mid**2)
        best.append((worst+F(16,10**9),k))
    cost,k=min(best)
    print("box only c/100",k,"risk micro",up(cost))
