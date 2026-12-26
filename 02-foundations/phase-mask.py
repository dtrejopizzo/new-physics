"""Reversed phase mask tests using the independently enclosed displacement packet data."""
import json
from pathlib import Path
from runpy import run_path
from fractions import Fraction as F
from itertools import product
lib=run_path(str(Path(__file__).with_name('shift-games.py')))
check,report,q,U,t,I,real,pd,adjust=[lib[k] for k in
    'check report q U t I real pd adjust'.split()]

def game(ids,witness):
    Y,M=witness
    def hermitian(M):
        H=real(M)
        check(all(abs(H[i][j]-H[j][i])<=2 for i in I for j in I))
        return [[int(F(H[i][j]+H[j][i],2)) for j in I] for i in I]
    Y=adjust(hermitian(Y),10000)
    M=[adjust(hermitian(z),10000) for z in M]
    n=len(M)
    check(n==2**len(ids))
    denom=q+20000*n
    pd([[denom*(i==j)-sum(z[i][j] for z in M) for j in I] for i in I])
    blank=F(sum(q*q-min(t[2*k:2*k+2]) for k in ids),2*q*q*len(ids))
    lower=0
    scale0=2*len(ids)*q*q*100
    for E,s in zip(M,product((0,1),repeat=len(ids))):
        pd(E)
        ix=[2*k+a for k,a in zip(ids,s)]
        R=[[sum(3*(V[i][k]*V[j][k]+V[i][k+8]*V[j][k+8])
                  +W[i][k]*W[j][k]+W[i][k+8]*W[j][k+8]
                  for k in ix) for j in I] for i in I]
        pd([[Y[i][j]*(scale0//q)-R[i][j] for j in I] for i in I])
        lower+=sum(E[i][j]*R[i][j] for i in I for j in I)
    err=F('4e-6')
    lo=blank+F(lower,2*denom*scale0)-err
    hi=blank+F(sum(Y[i][i] for i in I),2*q)+err
    check(0<hi-lo<F('9e-6'))
    return lo,hi

def times_i(A,i):
    return [(-1 if i<8 else 1)*x for x in A[i^8]]
V=[[5*x for x in row] for row in U]
for i in I:
    if i%8 in (0,2):
        V[i]=[3*x+4*y for x,y in zip(U[i],times_i(U,i^2))]
data=json.loads(Path(__file__).with_suffix('.json').read_text())
check(len(data)==2)
arms=[]
for sign,games in zip((1,-1),data):
    W=[]
    for i in I:
        h=(i%8*sign)%4
        W.append([(1 if h<2 else -1)*x for x in
                  (times_i(V,i) if h%2 else V[i])])
    check(len(games)==3)
    a,b,c=[game(ids,w) for ids,w in zip([(0,2),(1,3),(0,1,2,3)],games)]
    e=[(x+y)/2 for x,y in zip(a,b)]
    gap=[e[0]-c[1],e[1]-c[0]]
    for name,bounds in zip(('early','common','gain'),(e,c,gap)):
        report(str(sign)+' '+name,*bounds)
    arms.append((e,c,gap))
p,m=arms
err=F('.00011024')
for i in (0,1,2):
    a,b=(p,m) if i<2 else (m,p)
    lo=a[i][0]-b[i][1]-(4 if i==2 else 2)*err
    check(lo>[F('.000019'),F('.00126'),F('.00078')][i])
    print('robust contrast floor 1e-9',int(lo*10**9))
check(2*400000000*F('.00019')**2>10)
print('PASS reversed masks')
