"""Exact posterior contrasts, decoder duality, and hidden response bracket."""
from fractions import Fraction as F
poles=(F(1),F(3,2),F(2))
def response(z):
    return [(r-1)*(r-z)/((r+1)*(r+z)) for r in poles]
a,b=poles[1:]
for _ in range(80):
    mid=(a+b)/2
    if sum(response(mid))>0:
        a=mid
    else:
        b=mid
assert sum(response(a))>=0>=sum(response(b))
assert b-a==F(1,2**81)
print('hidden zero bracket',a,b)
u=[F(1,3)]*3
for f in (F(1,10),F(1,2),F(1)):
    for flagged in (False,True):
        k=f if flagged else f*f
        post=[(1-f,u)] if flagged else []
        for j in range(3):
            h=F(1) if flagged else f
            post.append(((f if flagged else F(1))/3,[h*(i==j)+(1-h)/3 for i in range(3)]))
        for i in range(3):
            for j in range(3):
                assert sum(p*(v[i]-u[i])*(v[j]-u[j]) for p,v in post)==k*((i==j)-u[j])/3
                assert sum(p*(1+3*(v[i]-u[i])/k)*v[j] for p,v in post)==int(i==j)
        print(f,flagged,k)
