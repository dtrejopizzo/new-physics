"""Exact string exclusion and very small visibility. Integers and fractions only."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path
import json

lib=run_path(str(Path(__file__).with_name('shift-games.py')))
A,S,G,U,q,norm,t,I,real,pd,adjust,check=[lib[k] for k in
    'A S G U q norm t I real pd adjust check'.split()]
J=range(8)
# Tight transfer using the full Gram and a uniform spectral floor.
pd(adjust(G,-int(q*q*F('4.1e-8'))))
sqerr=F(0)
for i in J:
    for j in range(i,8):
        for k in (j,8+j):
            z=F(G[i][k],q*q)-F(A[i][k],S**3)/norm*(-1 if k>=8 else 1)
            sqerr+=(1+(i!=j))*(abs(z)+F('1e-16'))**2
check(sqerr<F('4.6e-14')**2)
check(F('4.1e-8')-F('4.6e-14')>F('.0002')**2)
err=F('8.5e-11')
check((err-F('4.6e-14'))**2>sqerr/(2*F('.0004')**2))
unit=10**16
Y,M,prices,encoder,readers,tilted=json.loads(Path(__file__).with_suffix('.json').read_text())
words=list(product((0,1),repeat=4))
core=[0,1,2,3,4,7,12,15]
blank=F(sum(q*q-min(t[2*j:2*j+2]) for j in range(4)),8*q*q)
scale=8*q*q
def reward(w):
    cols=[2*j+b for j,b in enumerate(w)]
    return [[sum(U[i][k]*U[j][k]+U[i][k+8]*U[j][k+8] for k in cols) for j in I] for i in I]
R=list(map(reward,words))
def upper(price,allowed):
    H=real(price)
    for s in allowed:
        pd([[H[i][j]*(scale//unit)-R[s][i][j] for j in I] for i in I])
    return blank+F(sum(H[i][i] for i in J),unit)+err
def show(label,lo,hi):
    print(label,int(lo*10**15),int(hi*10**15)+1)
allwords=range(16)
Cmax=upper(Y,allwords)
check(len(M)==16 and len(prices)==9 and len(readers)==2)
effects=[real(m) for m in M]
value=0
for H,B in zip(effects,R):
    pd(H)
    value+=sum(H[i][j]*B[i][j] for i in I for j in I)
den=unit+1000
pd([[den*(i==j)-sum(H[i][j] for H in effects) for j in I] for i in I])
Cmin=blank+F(value,2*den*scale)-err
show('common',Cmin,Cmax)
bounds=[upper(H,set(allwords)-{s}) for s,H in zip(core,prices)]
bounds.append(upper(prices[-1],core))
for label,cap in zip(core+['core only'],bounds):
    print('upper excluding',label if label!='core only' else 'noncore',int(cap*10**15)+1)
Dmax=max(bounds)
delta=Cmin-Dmax
check(delta>F('4.8e-10'))
# Strict gain needs v^2 > delta/(8b+6delta).
b=Cmax-F('.5')
check(F('.000022')**2*(8*b+6*delta)<delta)
def matrix(M):
    X=real(M)
    for i in I:
        check(sum(abs(sum(X[k][i]*X[k][j] for k in I)-unit**2*(i==j)) for j in I)
              <unit**2*F('1e-14'))
    return X
W=matrix(encoder)
B=list(map(matrix,readers))
coh=diag=0
for i in J:
    a=i//2
    y=[sum(W[j][k]*U[k][i] for k in I) for j in I]
    for r,s in enumerate(core):
        if words[s][a]!=i%2:
            continue
        for l in (r,r+8):
            row=B[a%2][l]
            coh+=sum(row[k]*y[k] for k in I)**2
            diag+=sum((row[k]*y[k]+row[k+8]*y[k+8])**2 for k in J)
def probability(v):
    return blank+(v*coh+(1-v)*diag)/(scale*unit**4)
for v in [F(0),F('.000225')]:
    extra=err+F('1e-13')
    low,high=probability(v)-extra,probability(v)+extra
    show('fixed '+str(v),low,high)
    if v:
        check(low>Cmax)
    else:
        check(high<Dmax)
print('PASS positive onset')
# Uniform first-order certificate. Each signal of the first pair is rotated.
def K(i,j):
    return (int((i%8,j%8)==(0,2))-int((i%8,j%8)==(2,0))) if i//8==j//8 else 0
H=real(tilted)
for s in allwords:
    P=R[s&10]  # second pair held fixed, so its commutator cancels in total
    L=[[sum(K(i,k)*P[k][j]-P[i][k]*K(k,j) for k in I) for j in I] for i in I]
    pd([[H[i][j]*(scale*1000//unit)-1000*R[s][i][j]+L[i][j] for j in I] for i in I])
cap=blank+F(sum(H[i][i] for i in J),unit)+2*err
print("perturbed upper at 1e-15",int(cap*10**15)+1)
check(Cmin-cap>F('.000024'))
check(F('.024')*F('.012')-F('.012')**2==F('.000144'))
print('PASS uniform first-order witness')
