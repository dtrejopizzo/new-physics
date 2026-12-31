from fractions import Fraction as F
from itertools import product

# Modes 0..2 source, 3..5 bath. Each output includes 1/sqrt(2).
def apply(i,d,j):
    if (j>>i)&1==d:return 0,j
    return (-1)**(bin(j%2**i).count("1")),j^(1<<i)
def moment(rho,ops):
    z=0
    for (j,k),v in rho.items():
        for rows in product((0,3),repeat=len(ops)):
            a=j;s=1
            for (i,d),r in zip(reversed(ops),rows):
                sign,a=apply(i+r,d,a)
                s*=sign
                if not s:break
            if s and a==k:z+=s*v
    return F(z,2**(len(ops)//2))
def state(t,b,delta):
    P=F(1,4)-b*b+delta
    assert 0<P and (F(1,2)-P)**2-b*b>P*P
    pair={(0,0):P,(1,1):F(1,2)-P,(2,2):F(1,2)-P,(3,3):P,(1,2):b,(2,1):b}
    src={(0,0):F(1)} if t is None else {(i,j):u*v/(1+t*t) for i,u in [(1,1),(2,t)] for j,v in [(1,1),(2,t)]}
    return {(i+8*f+16*a,j+8*f+16*c):x*y/2 for (i,j),x in src.items() for (a,c),y in pair.items() for f in (0,1)}
op=[(0,1),(1,1),(1,0),(2,0)]
co=[(1,1),(2,1),(2,0),(1,0)]
for t in [F(1,8),F(1,4),F(1,2)]:
    u=t*F(17,16)
    g=t*(1+u*u)/(u*(1+t*t))
    for b in [F(1,8),F(1,16)]:
        delta=F(-1,64)
        target=b/g
        d=delta+target**2-b**2
        assert d<0 and target*g==b
        assert moment(state(None,b,delta),co)==moment(state(None,target,d),co)
        for r,v,h in [(t,b,delta),(u,target,d)]:
            dx=moment(state(r,v,h),op)-moment(state(None,v,h),op)
            assert dx==-r*v/(4*(1+r*r))
        print(t,b,g,"compensated")
