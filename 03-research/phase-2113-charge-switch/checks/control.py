from fractions import Fraction as F
from itertools import product
from math import prod,isqrt
def experiment(e,alt,d):
    tab={}
    for j in (1,2):
        for s,L in ((0,F(1,100)),(j,F(99,100))):
            for a,b in product(range(2),repeat=2):
                W=L*F(1 if a==b else 19,40)
                p=[e*(s==1)/2,e*(a+(s==2 and alt==b))/2,e*b/2]
                for bits in product(range(2),repeat=3):
                    row=tab.setdefault(bits[:d],[0,0])
                    row[j-1]+=W*prod(t if bit else 1-t for t,bit in zip(p,bits))
    assert all(sum(v[i] for v in tab.values())==1 for i in (0,1))
    return {k:((a+b)/2,(a-b)/2) for k,(a,b) in tab.items()}
from itertools import permutations
from math import factorial,comb
D=10**110
def root(x):
    return F(isqrt(x.numerator*D**2//x.denominator),D)
def blocks(e,y,g,b):
    L=F(99,100)
    a,c=root(1-y),root(y)
    t=experiment(e,0,3);u=experiment(e,1,3)
    keys=['000','100','010','001','110','101','011','111']
    A=[[[F(0)]*8 for _ in keys] for _ in range(4)]
    for i,key in enumerate(keys):
        k=tuple(map(int,key))
        for h,j in enumerate((0,3)):
            A[j][i][i]=(1-y)*t[k][h]+y*u[k][h]
    for i,j,f,h in [(2,3,e*g*b*(1-L/2-e*L/4),e*g*b*(L/2-e*L/4)),(4,5,e*e*L*g*b/4,e*e*L*g*b/4)]:
        for l,r in [(0,f),(3,h)]:
            A[l][i][j]=A[l][j][i]=r
    for i,j,r in [(1,2,e*g*L/8*(a+(1-e/2)*c)),(1,3,e*e*L*b*c/4),(4,6,e*e*L*b*c/4),(5,6,e*e*L*g*c/16)]:
        A[1][i][j]=A[1][j][i]=A[2][i][j]=r
        A[2][j][i]=-r
    return A
pairs=[(i,j) for block in [[0],[1,2,3],[4,5,6],[7]] for i in block for j in block]
def solve(A):
    r=A[0]
    m=[[(r[i][k] if l==j else F(0))+(r[l][j] if k==i else F(0)) for k,l in pairs]+[2*a[i][j] for a in A[1:]] for i,j in pairs]
    for i in range(20):
        assert m[i][i]>0
        m[i]=[v/m[i][i] for v in m[i]]
        for j in range(20):
            if i!=j and m[j][i]:
                m[j]=[v-m[j][i]*w for v,w in zip(m[j],m[i])]
    return [[int(row[k]*D) for row in m] for k in range(20,23)]
for e,y in [(F(9,10),F(157,200)),(F(1),F(33,40))]:
    h=solve(blocks(e,y,F(1,2),F(9,80)))[0]
    u,v=[h[pairs.index((1,j))] for j in (2,3)]
    gap=isqrt((u*u+v*v)*10**12//D**2)
    print(e,gap)
    assert 316000<=gap<331000
    assert all(h[pairs.index((i,j))]==0 for i in (1,2,3) for j in (1,2,3) if 1 not in (i,j) or i==j)
    assert F(22,7)*(F(1,2)-F(4,3)*F(316,1000))<F(1,4)
for q in range(4):
    for label in range(4):
        vals=[0]*4
        for k in range(4):
            vals[(k*(q-label))%4]+=1
        assert (vals[0]-vals[2],vals[1]-vals[3])==(4*(q==label),0)
    for bits in product((0,1),repeat=3):
        if sum(bits)!=q: continue
        for lam in product((0,1),repeat=3):
            if q==1:
                weights=lam
                goal=lam[bits.index(1)]
            elif q==2:
                weights=[F(sum(lam),2)-x for x in lam]
                goal=lam[bits.index(0)]
            else:
                continue
            assert sum(x*z for x,z in zip(bits,weights))==goal
print('density links per data site',9+3*3*1023,'data total',96000*(9+3*3*1023))
print('unary register rails',3*1024,'peak rails including terminal extension',4*1024)
for k in range(1024):
    bits=[(k>>j)&1 for j in range(10)]
    assert sum(b*2**j for j,b in enumerate(bits))-1024*bits[-1]==(k if k<512 else k-1024)
    for i in range(10):
        assert ((k>>i)&1)==bits[i]
links=sum((k>>i)&1 for k in range(1024) for i in range(10))
assert links==5120
for B in (160,250):
    total=99*96000+9*4000+6*B*links
    print('batches, dual rail links incl pilots, uniform link allowance in 1e-16',B,total,10**16//(50000*total))
