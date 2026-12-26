"""Exact dual and primal checks for ten logical rows and one additional path."""
import json
from itertools import product
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

d=run_path(str(Path(__file__).with_name('critical.py')))
Q,X,Y,act,check,pd=[d[k] for k in ('Q','X','Y','act','check','positive')]
# Rows are conjugate to the optimal decomposition columns.
U=[a+b for a,b in zip(X,Y)]+[[-w for w in b]+a for a,b in zip(X,Y)]
I=range(20)
t=[sum(r[i]**2 for r in U) for i in range(8)]
check(all(0<a<Q**2 for a in t))
q=10**14
scale=32*Q**2
def adjusted(M):
    check(len(M)==10 and all(len(row)==10 for row in M))
    H=[[M[i%10][j%10][int(i//10!=j//10)]*(-1 if i<10<=j else 1)
        for j in I] for i in I]
    check(all(abs(H[i][j]-H[j][i])<=4 for i in I for j in I))
    return [[int(F(H[i][j]+H[j][i],2))+10000*(i==j) for j in I] for i in I]
def interval(ids,v,split,game):
    price,ms=game
    H=adjusted(price)
    E=[adjusted(m) for m in ms]
    check(len(E)==4)
    denom=q+80000
    pd([[denom*(i==j)-sum(e[i][j] for e in E) for j in I] for i in I])
    blank=F(sum(Q**2-min(t[2*k:2*k+2]) for k in ids),4*Q**2)
    flags=lower=0
    for e,s in zip(E,product((0,1),repeat=2)):
        pd(e)
        ix=[2*k+a for k,a in zip(ids,s)]
        R=[[sum(U[i][k]*U[j][k]+U[i][k+8]*U[j][k+8] for k in ix) for j in I] for i in I]
        if split>=0:
            flags=max(flags,(4-v)*R[split][split])
        Z=[[2*v*R[i][j]+(4-v)*(1 if i%10==split else 2)*(i==j)*R[i][j]
            for j in I] for i in I]
        pd([[H[i][j]*(scale//q)-Z[i][j] for j in I] for i in I])
        lower+=sum(e[i][j]*Z[i][j] for i in I for j in I)
    base=blank+F(flags,scale)
    err=F('1e-10')
    lo=base+F(lower,2*denom*scale)-err
    hi=base+F(sum(H[i][i] for i in range(10)),q)+err
    check(0<hi-lo<F('6e-8'))
    return lo,hi

def report(name,a,b):
    print(name,int(a*10**9),int(b*10**9)+1)
data=json.loads(Path(__file__).with_suffix('.json').read_text())
check(len(data)==2)
for v,table in zip((2,3),data):
    print("visibility quarters",v)
    check([k for k,_ in table]==[-1,0,1,4,6,7])
    res={}
    for k,(g,h) in table:
        a=interval((0,2),v,k,g)
        b=interval((1,3),v,k,h)
        res[k]=tuple((x+y)/2 for x,y in zip(a,b))
        report('base' if k<0 else 'split '+str(act[k]),*res[k])
    a,b=res[-1]
    c,e=res[6]
    check(all(c>upper for k,(_,upper) in res.items() if k!=6))
    if v==2:
        half11=e
    report("gain",c-b,e-a)
    check(e-a<F('.00034') and c-b>F('.00033'))

# Improved temporal tail from the original phase polynomial.
gram,raw,scale_f,shift,deriv,norm=[d[k] for k in ('gram','raw','scale','shift','deriv','norm')]
df=scale_f(F(1,2),shift(deriv(raw)))
g=scale_f(F(1,2),deriv(df))
check(gram(df,df)<F('3.5')**2*norm and 100*gram(g,g)<170**2*norm)
check(raw[:2]==[0,0] and gram(raw[2:],raw[2:])<F('2.5')**2*norm)
k=F('.1')
w=F('.065')
y=k-w
A=k/y
B=w*k/(4*y*y)
D=k/(2*y)+k*k/(y*y)
check(A<3 and B<F('1.33') and D<10)
first=3*F('3.5')+F('1.33')*F('2.5')
second=9*170+4*3*F('1.33')*350+(10*F('1.33')+F('1.33')**2)*250
check(second+first+F('.5')<11000)
loss=2*F(11000+3*600,4*25000**2)
cut=F('.6329')
margin=min(c-cut,cut-b)-loss-F('.0001')
check(margin>F('.000055') and 2*1300000000*margin**2>7)
check(e<F('.6331'))
print("PASS calibrated comparison")
# Use the verified critical decomposition to get the common benchmark.
common=F(sum(Q**2-min(t[2*j:2*j+2]) for j in range(4)),8*Q**2)
common+=F(sum(X[i][k]**2+Y[i][k]**2 for i,s in enumerate(act)
              for j in range(4) for k in [2*j+((s>>(3-j))&1)]),8*Q**2)
safe=F('1e-10')
lo=(common-safe+2*a)/3
hi=(common+safe+2*b)/3
report('three copies of each row at .5',lo,hi)
margin=min(lo-F('.62884'),F('.62884')-half11)-loss-F('.0001')
check(margin>F('.00069') and 2*8000000*margin**2>7)
print("PASS thirty paths")
