"""Integer bounds for triangular path storage at v=1/4."""
import json
from itertools import permutations,product
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

d=run_path(str(Path(__file__).with_name('critical.py')))
Q,X,Y,act,check,pd=[d[k] for k in ('Q','X','Y','act','check','positive')]
# Samples of (5x,5y) with weights in units of 1/176.
settings=[(5,3,-4,3,4),(50,4,-3,4,-3),(25,4,3,3,4),
          (25,5,0,3,-4),(25,4,-3,3,-4),(30,4,3,0,5),(16,0,5,0,5)]
check(all(a*a+b*b==c*c+e*e==25 for w,a,b,c,e in settings))
check([sum(w*x for w,x in zip([row[0] for row in settings],col)) for col in
       zip(*[(1,a,b,c,e,a*c-b*e,a*e+b*c) for w,a,b,c,e in settings])]
      ==[176,660,0,440,0,0,-1100])
print("Seven phase settings checked")
tables,primal,mixer,uy,um,cheap=json.loads(Path(__file__).with_suffix('.json').read_text())
q=10**14
I=range(6)
J=range(3)
def block(M):
    check(len(M)==3 and all(len(row)==3 for row in M))
    return [[M[i%3][j%3][int(i//3!=j//3)]*(-1 if i<3<=j else 1)
             for j in I] for i in I]
def adjust(M):
    W=block(M)
    check(all(abs(W[i][j]-W[j][i])<=2 for i in I for j in I))
    return [[int(F(W[i][j]+W[j][i],2))+100*(i==j) for j in I] for i in I]
U=block(mixer)
check(max(sum(abs(sum(row[i]*row[j] for row in U)-q*q*(i==j)) for j in I)
          for i in I)*10**12<q*q)
pop=[[a*a+b*b for a,b in zip(x,y)] for x,y in zip(X,Y)]
mass=[sum(r[j] for r in pop) for j in range(8)]
check(max(mass)<Q*Q)
baseline=[sum(max(row[j:j+2]) for j in range(0,8,2)) for row in pop]
unit=8*Q*Q
C=F(sum(baseline)+sum(Q*Q-min(mass[j:j+2]) for j in range(0,8,2)),unit)
def certify(p,prices,effects=None,sign=1,rotate=False):
    L=[X[i] for i in p]+[[-x for x in Y[i]] for i in p]
    D=4*unit
    if rotate:
        L=[[sum(U[i][j]*L[j][k] for j in I) for k in range(8)] for i in I]
        D*=q*q
    H=[[4,3,0],[3,4,2],[0,2,4]]
    T=[[0,0,-sign],[0,0,0],[sign,0,0]]
    def entry(i,j,ix):
        a,b=i%3,j%3
        def dot(c,e):
            return sum(L[c][k]*L[e][k] for k in ix)
        re=dot(a,b)+dot(a+3,b+3)
        im=dot(a+3,b)-dot(a,b+3)
        if i//3==j//3:
            return H[a][b]*re-T[a][b]*im
        return (1 if i>=3 else -1)*(H[a][b]*im+T[a][b]*re)
    lo=hi=0
    for h,axes in enumerate(((0,2),(1,3))):
        A=adjust(prices[h])
        hi+=sum(A[i][i] for i in J)
        if effects is not None:
            E=[adjust(m) for m in effects[h]]
            check(len(E)==4)
            pd([[(q+800)*(i==j)-sum(e[i][j] for e in E) for j in I] for i in I])
        for n,bits in enumerate(product((0,1),repeat=2)):
            ix=[2*k+b for k,b in zip(axes,bits)]
            R=[[entry(i,j,ix) for j in I] for i in I]
            pd([[A[i][j]*(D//q)-R[i][j] for j in I] for i in I])
            if effects is not None:
                pd(E[n])
                lo+=sum(E[n][i][j]*R[i][j] for i in I for j in I)
    base=F(sum(baseline[i] for i in p),unit)
    return F(lo,2*(q+800)*D)-base,F(hi,q)-base

P=list(permutations(range(10),3))
check(len(tables)==len(P))
flip=[act.index(x^3) for x in act]
def code(p):
    return sum(1<<i for i in p)
masks=[code(t) for t in P]
mirror=[code([flip[i] for i in t]) for t in P]
scores=[certify(p,tables[i],primal.get(str(i))) for i,p in enumerate(P)]
A,B=459,652
check([tuple(act[k] for k in P[i]) for i in [A,B]]==[(12,3,4),(15,0,7)])
check(set(primal)=={str(A),str(B)})
def report(name,x):
    print(name,int(x[0]*10**12),int(x[1]*10**12)+1)
    check(x[0]<=x[1])
def optimal(second,j):
    check(masks[A]&second[j]==0)
    lo=C+scores[A][0]+scores[j][0]
    # The finite witness fixes the orientation of the first triangle.
    hi=C+max(scores[i][1]+scores[k][1] for i,x in enumerate(masks)
             for k,y in enumerate(second) if x&y==0)
    return lo-F('3e-11'),hi+F('3e-11')
def gap(x,y):
    return x[0]-y[1],x[1]-y[0]
print("scale 1e12")
same=optimal(masks,B)
opposite=optimal(mirror,A)
report("fallback ++",same)
report("fallback +-",opposite)
diff=gap(opposite,same)
report("fallback contrast",diff)
check(0<diff[0]<=diff[1]<F('1e-9'))
f,g=[certify(P[A],uy[i],um[i],s,True) for i,s in enumerate((1,-1))]
check(f[0]>g[1]>0)
def arm(x,y):
    return C+x[0]+y[0]-F('3e-11'),C+x[1]+y[1]+F('3e-11')
low,high=arm(f,g),arm(f,f)
report("paired ++",low)
report("paired +-",high)
report("paired contrast",gap(high,low))
report("paired reverse +-",arm(g,g))
err=F('.00011024')
cut=F('.625266')
margin=min(high[0]-cut,cut-low[1])-err
print("cut margin floor",int(margin*10**12))
check(margin>F('.00024') and 2*61000000*margin**2>7)
check(low[0]-err>C+F('.0013'))
print("PASS finite triangle discrimination")

def cost(p):
    L=[X[i] for i in p]+[[-x for x in Y[i]] for i in p]
    W=[[sum(U[i][j]*L[j][k] for j in I) for k in range(8)] for i in I]
    new=sum(max(W[i][k]**2+W[i+3][k]**2 for k in (j,j+1))
            for j in range(0,8,2) for i in J)
    loss=2*F(sum(baseline[t] for t in p)*q*q-new,unit*q*q)
    return loss-F('4e-11'),loss+F('4e-11')
report("population loss",cost(P[A]))
U=block(cheap[0])
check(max(sum(abs(sum(row[i]*row[j] for row in U)-q*q*(i==j)) for j in I)
          for i in I)*10**12<q*q)
p=(4,3,9)
check(not code(p)&code([flip[i] for i in p]))
f,g=[certify(p,cheap[1][i],cheap[2][i],s,True) for i,s in enumerate((1,-1))]
check(f[0]>g[1]>0 and cost(p)[1]<F('.001'))
report("alternative loss",cost(p))
low,high=arm(f,g),arm(f,f)
report("alternative ++",low)
report("alternative +-",high)
report("alternative contrast",gap(high,low))
check(gap(high,low)[1]<2*err)
check(gap(high,low)[0]>2*(F('.00003024')+F('.000022')))
check(2*7300000000*F('.000022')**2>7)
print("PASS alternative control")
