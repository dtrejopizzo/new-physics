"""Certified support lines for sign recovery and one-bit orientation sensing."""
from itertools import product
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
from math import isqrt
import json

d=run_path(str(Path(__file__).with_name('finite-sectors.py')))
Q,q,I,J,X,Y,P,masks,flip,scores,A,B,C,baseline,unit,adjust,pd,check=[
    d[k] for k in 'Q q I J X Y P masks flip scores A B C baseline unit adjust pd check'.split()]
S=10**7
axes=((0,2),(1,3))
err=F('3e-11')
def block(z,ix,sign):
    def entry(i,j):
        a,b=i%3,j%3
        def dot(r,s):
            return sum(z[r][k]*z[s][k] for k in ix)
        re=dot(a,b)+dot(a+3,b+3)
        im=dot(a+3,b)-dot(a,b+3)
        u=[[4,3,0],[3,4,2],[0,2,4]][a][b]
        v=[[0,0,-sign],[0,0,0],[sign,0,0]][a][b]
        if i//3==j//3:
            return u*re-v*im
        return (1 if i>=3 else -1)*(u*im+v*re)
    return [[entry(i,j) for j in I] for i in I]
def rows(k):
    return [X[i] for i in P[k]]+[[-a for a in Y[i]] for i in P[k]]
def mass(k):
    return F(sum(baseline[i] for i in P[k]),unit)
def trace(H,R):
    return sum(H[i][j]*R[i][j] for i in I for j in I)
def certify(k,t,x,prices,effects=None):
    z=rows(k)
    upper=0
    correct=[0,0]
    events=[0,0]
    denom=q+1600
    for u,ax in enumerate(axes):
        H=adjust(prices[u])
        upper+=sum(H[i][i] for i in J)
        if effects is not None:
            M=[adjust(m) for part in effects[u] for m in part]
            check(len(M)==8)
            for m in M:
                pd(m)
            leftover=[[denom*(i==j)-sum(m[i][j] for m in M) for j in I] for i in I]
            pd(leftover)
            M[0]=[[M[0][i][j]+leftover[i][j] for j in I] for i in I]
        allix=[2*j+b for j in ax for b in (0,1)]
        W=[block(z,allix,s) for s in (1,-1)]
        for n,(flag,l,r) in enumerate(product((0,1),repeat=3)):
            ix=[2*ax[0]+l,2*ax[1]+r]
            a,b=[block(z,ix,s) for s in (1,-1)]
            Z=[[(S+x)*a[i][j]+(S-x)*b[i][j]+2*t*flag*(W[1][i][j]-W[0][i][j])
                for j in I] for i in I]
            pd([[H[i][j]*(8*S*unit//q)-Z[i][j] for j in I] for i in I])
            if effects is not None:
                for h,R in enumerate((a,b)):
                    correct[h]+=trace(M[n],R)
                    events[h]+=flag*trace(M[n],W[h])
    D=8*unit*denom
    return F(upper,q)-mass(k),[F(x,D)-mass(k) for x in correct],[F(x,D) for x in events]

def distinguish(k):
    z=rows(k)
    result=0
    for ax in axes:
        ix=[2*j+b for j in ax for b in (0,1)]
        a=sum(z[0][i]*z[2][i]+z[3][i]*z[5][i] for i in ix)
        b=sum(z[3][i]*z[2][i]-z[0][i]*z[5][i] for i in ix)
        result+=isqrt(a*a+b*b)+1
    return F(result,2*unit)
def show(name,a,b):
    check(0<=a<=b)
    print(name,int(a*10**12),int(b*10**12)+1)
best=[max(scores[j][1] for j,y in enumerate(masks) if x&y==0) for x in masks]
lookup={p:i for i,p in enumerate(P)}
mirror=[lookup[tuple(flip[k] for k in p)] for p in P]
bounds=[(scores[i][1]+scores[mirror[i]][1])/2 for i in range(720)]
tv=[distinguish(i) for i in range(720)]
data=json.loads(Path(__file__).with_suffix('.json').read_text())
check([r[0] for r in data]==[0,1,30000,100000,300000])
print('Joint score and sensing, scale 1e12')
for t,x,y,e,extra in data:
    check(abs(x)<=S and mirror[A]==B and not masks[A]&masks[B])
    price,s,h=certify(B,t,x,y,e)
    weight=F(t,S)
    upper=[v+weight*a for v,a in zip(bounds,tv)]
    upper[A]=upper[B]=price
    for k,Y0 in extra.items():
        check(int(k) not in (A,B))
        upper[int(k)]=certify(int(k),t,0,Y0)[0]
    total=C+max(v+b for v,b in zip(upper,best))+err*(1+2*weight)
    lower=C+scores[A][0]+min(s)-err
    delta=h[1]-h[0]-2*err
    low=lower+weight*delta
    print('lambda numerator over 1e7',t)
    show('joint support',low,total)
    show('min success',lower,C+scores[A][1]+min(s)+err)
    check(total-low<F('3e-9'))
    if t==0:
        robust=total
        continue
    show('flag ++',h[0]-err,h[0]+err)
    show('flag +-',h[1]-err,h[1]+err)
    show('contrast',delta,delta+4*err)
    cut=F(round((h[0]+h[1])*500000),1000000)
    margin=min(cut-h[0],h[1]-cut)-err-F('.00011024')
    N=int(7/(2*margin**2))+1
    print('cut ppm',int(cut*10**6),'margin floor',int(margin*10**12),'sufficient launches',N)
    check(0<margin and 2*N*margin**2>7)
    if t==1:
        check(robust-lower<F('1e-9') and delta>F('.00694') and N<310000)
    if t==300000:
        check(delta>F('.01408') and N<74000 and lower>F('.63250'))
print('PASS joint sensing')

# Adaptive policy. Action 0 expects ++, action 1 expects +-.
oracles=[d['same'][1],d['opposite'][1]]
feedback=json.loads(Path(__file__).with_name('flag-feedback.json').read_text())
check(len(feedback)==2)
cost=F('1e-5')
eps=F('.00011024')
m=F('.0033')
for i,(y,e) in enumerate(feedback):
    price,s,h=certify(B,1,(1-2*i)*S,y,e)
    for j in (0,1):
        lo=C+scores[A][0]+s[j]-err
        hi=C+scores[A][1]+s[j]+err
        show('action '+str(i)+' arm '+str(j),lo,hi)
        show('event',h[j]-err,h[j]+err)
        check(oracles[j]-lo<(F('3e-10') if i==j else cost))
    cut=F(round((h[0]+h[1])*500000),1000000)
    print('center ppm',int(cut*10**6))
    check(min(cut-h[0],h[1]-cut)-eps-err>m)
mistakes=1+1/(2*m*m)
check(mistakes<45915 and mistakes*cost<F('.46') and mistakes*(cost+2*eps)<11)
print('PASS feedback bound')
