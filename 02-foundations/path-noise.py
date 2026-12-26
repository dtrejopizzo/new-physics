"""Visibility tests using the independently enclosed displacement packet data."""
import json
from pathlib import Path
from runpy import run_path
from fractions import Fraction as F
from itertools import product
lib=run_path(str(Path(__file__).with_name('shift-games.py')))
check,report,q,U,t,I,real,pd,adjust=[lib[k] for k in
    'check report q U t I real pd adjust'.split()]

def game(ids,witness,mode,k):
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
    lower=fixed0=0
    scale0=2*len(ids)*q*q*20000
    for E,s in zip(M,product((0,1),repeat=len(ids))):
        pd(E)
        ix=[2*k+a for k,a in zip(ids,s)]
        R=[[sum(U[i][k]*U[j][k]+U[i][k+8]*U[j][k+8] for k in ix) for j in I] for i in I]
        def twice(i,j):
            a,b=i%8,j%8
            if mode and max(a,b)<2:
                return R[i][j]+R[i^1][j^1]
            return 2*R[i][j] if a==b else 0
        Z=[[twice(i,j) for j in I] for i in I]
        fixed0+=sum(E[i][j]*Z[i][j] for i in I for j in I)*10000
        R=[[2*k*R[i][j]+(10000-k)*Z[i][j] for j in I] for i in I]
        pd([[Y[i][j]*(scale0//q)-R[i][j] for j in I] for i in I])
        lower+=sum(E[i][j]*R[i][j] for i in I for j in I)
    err=F('4.1e-6') if k>10000 else F('4e-6')
    lo=blank+F(lower,2*denom*scale0)-err
    hi=blank+F(sum(Y[i][i] for i in I),2*q)+err
    check(0<hi-lo<F('9e-6'))
    return lo,hi,blank+F(fixed0,2*denom*scale0)-err

grid=[[8811,8815,9405,9409,9200],[7733,7743,8887,8893,9200]]
data=json.loads(Path(__file__).with_suffix('.json').read_text())
check(len(data)==13)
E=lib['early']
C=lib['c']
half=[(x+y)/2 for x,y in zip(E,C)]
for m,points in enumerate(grid):
    print('basis',m)
    for i,k in enumerate(points):
        mode,h,games=data[5*m+i]
        check(mode==m and h==k)
        a,b=[game(idx,w,m,k) for idx,w in zip([(0,2),(1,3)],games)]
        early=[(a[j]+b[j])/2 for j in range(2)]
        report('early '+str(k),*early)
        if i<4:
            goal=C if i<2 else half
            check(early[1]<goal[0] if i%2==0 else early[0]>goal[1])
    c=game((0,1,2,3),games[2],m,9200)
    report('common 9200',*c[:2])
    report('same noise gap 9200',early[0]-c[1],early[1]-c[0])
    cut=F('.6313')
    margin=early[0]-F('.000612')-cut if m else cut-early[1]-F('.0001')
    check(margin>F('.0019') and 2*1000000*margin**2>7)
    # Extrapolated common price. Compare at 0, .5, .92, 1 and beyond.
    mode,k,w=data[11+m]
    check(mode==m and k==10100)
    extension=game((0,1,2,3),w,m,k)
    slope=(E[0]-early[1])/F('.08')-(extension[1]-C[0])/F('.01')
    check(slope>F('.004'))
    report('extrapolated common',*extension[:2])
    print('slope margin floor 1e-6',int(slope*10**6))
    D=lib['data'][1][0]
    # For each dephased path sum the largest squared entry per axis.
    mass=sum(q*q-min(t[2*j:2*j+2]) for j in range(4))
    for i in range(8):
        def pop(j):
            if m and i<2:
                return F(sum((D[0][j][a]+(-1)**i*D[1][j][a])**2 for a in (0,1)),2)
            return sum(x*x for x in D[i][j])
        mass+=sum(max(pop(2*j),pop(2*j+1)) for j in range(4))
    E0=F(mass,8*q*q)+F('.000004')
    check(early[1]-c[0]<F('.016'))
    if not m:
        check(E0-c[2]<F('.016'))
    print('dephased early upper at 1e-9',int(E0*10**9)+1)
m,k,games=data[10]
check((m,k)==(1,5000))
a,b,c5=[game(ids,w,m,k) for ids,w in zip([(0,2),(1,3),(0,1,2,3)],games)]
e5=(a[1]+b[1])/2
check(E0-c5[2]<F('.016') and e5-c5[0]<F('.016'))
check(e5-c[2]-(c[0]-c[2])*F(50,92)<F('.016'))
print('PASS path contrast')
