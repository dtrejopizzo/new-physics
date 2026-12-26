"""Uniform bounds on the entire sign-optimal face, using GON dual slacks."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
from itertools import product

lib=run_path(str(Path(__file__).with_name("joint-sensing.py")))
A,B,best,bounds,C,err,axes,S,q,unit,rows,block,adjust,check,pd,robust=[
    lib[k] for k in 'A B best bounds C err axes S q unit rows block adjust check pd robust'.split()]
t,x,prices,*_=lib['data'][0]
check(t==0)
floor=F('.632555327233')
check(robust-floor<F('2e-10'))
check(C+err+max(best[k]+bounds[k] for k in range(720) if k not in (A,B))<floor-F('.00004'))
print("only second triples A and B, weighted slack below 2e-10")

# Rounded directions used only to give rational inequalities.
vectors=[
 [(1876388340,0),(5739274573,7960325648),(415892927,-11950731)],
 [(-521685553,0),(359441982,377739019),(-9780631523,1948128818)],
 [(-9808517267,0),(1078816697,1502734903),(599763513,-105901314)],
 [(-1852218404,0),(5746213556,7966160582),(-300990452,2662324)],
 [(6945665484,0),(958727754,963178774),(991324384,-6994864880)]]
I=range(6)
def eye(i,j):
    return int(i==j)
def projector(k):
    a,b=zip(*vectors[k])
    w=a+b
    h=tuple(-t for t in b)+a
    n=sum(t*t for t in w)
    return [[w[i]*w[j]+h[i]*h[j] for j in I] for i in I],n
z=rows(B)
scale=8*S*unit
for u,ax in enumerate(axes):
    H=adjust(prices[u])
    ix=[2*j+b for j in ax for b in (0,1)]
    plus,minus=[block(z,ix,s) for s in (1,-1)]
    delta=[[minus[i][j]-plus[i][j] for j in I] for i in I]
    # Both signs of .0075 I -/+ delta are positive definite.
    for sign in (1,-1):
        pd([[3*4*unit*eye(i,j)+sign*400*delta[i][j] for j in I] for i in I])
    def expect(k):
        P,n=projector(k)
        return F(sum(P[i][j]*delta[i][j] for i in I for j in I),2*n*4*unit)
    if u:
        check(expect(4)>F('.00671'))
    for a,bits in enumerate(product((0,1),repeat=2)):
        if u==1 and a==3:
            continue
        cols=[2*j+b for j,b in zip(ax,bits)]
        r,s=[block(z,cols,h) for h in (1,-1)]
        slack=[[H[i][j]*(scale//q)-(S+x)*r[i][j]-(S-x)*s[i][j] for j in I] for i in I]
        k=[[0,1,None,2],[3,None,None,None]][u][a]
        if k is None:
            P,n=[[0]*6 for i in I],1
        else:
            P,n=projector(k)
            check(abs(expect(k))<F(['.000020','.000253','.000272','.000012'][k]))
        # Subtract (I-P)/40000 with no division.
        pd([[40000*n*slack[i][j]-scale*(n*eye(i,j)-P[i][j]) for j in I] for i in I])
        if u:
            P,n=projector(4)
            pd([[40000*n*slack[i][j]-scale*P[i][j] for j in I] for i in I])
print("seven near-kernel tests and three event inequalities passed")
leak=F('2e-10')*40000
root=F('.00283')
check(root**2>leak)
op=F('.0075')
cost=op*(2*root+leak)
q0=(F('.000545')+3*cost+op*leak)/2
q1=F('.000012')+cost+2*op*leak
check(q0+q1+F('1e-10')<F('.0004'))
check(F('.00671')-2*op*root-F('1e-10')>F('.00666'))
print("PASS coarse below .0004, exact-effect refinement above .00666")
