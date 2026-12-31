from collections import defaultdict
from itertools import product,permutations
from math import gcd,isqrt
from functools import reduce,lru_cache
from fractions import Fraction as F

def pop(x): return bin(x).count('1')
site={(0,0):(1,0,0)}
for j in (1,2,4,8): site[j,j]=(2,0,0)
# e0,e1 mapped to plus and minus. Pair ordering ++,+-,-+,--.
for (i,s,t),(j,u,v) in product([(3,1,1),(9,1,-1),(6,-1,-1),(12,1,1)],repeat=2):
    site[i,j]=(2*s*u*(1+t*v),2*s*u*(t+v),2*s*u*(t-v))

@lru_cache(None)
def wedge(k,a,b):
    # old and fresh plus orbitals -> difference then mean
    out={0:1}
    for i in range(4):
        if not (a+4*b)>>i&1: continue
        nxt=defaultdict(int)
        for x,y in out.items():
            for j,c in ((i%2,1 if i<2 else -k),(2+i%2,1)):
                if not x>>j&1:
                    nxt[x+(1<<j)]+=y*c*(-1)**pop(x>>(j+1))
        out=nxt
    return [(m%4,m//4,c) for m,c in out.items() if c]

@lru_cache(None)
def fold(k,a,b,c,d):
    out=defaultdict(int)
    for h,g,u in wedge(k,a,c):
        for l,f,v in wedge(k,b,d):
            if h==l: out[g,f]+=u*v*(k*(k+1))**(2-pop(h))
    return [(g,f,v) for (g,f),v in out.items() if v]

def state(n):
    data=site
    den=25
    for k in range(1,n):
        nxt=defaultdict(lambda:[0,0,0])
        for (i,j),(r,x,y) in data.items():
            for (a,b),(s,u,v) in site.items():
                if not (r or s): continue
                sign=(-1)**(pop(i>>2)*pop(a%4)+pop(j>>2)*pop(b%4))
                for g,f,t in fold(k,i%4,j%4,a%4,b%4):
                    z=nxt[(i&~3)+g+((a>>2)<<(2*k+2)),(j&~3)+f+((b>>2)<<(2*k+2))]
                    z[0]+=sign*t*r*s
                    z[1]+=sign*t*(r*u+s*x)
                    z[2]+=sign*t*(r*v+s*y)
        den*=25*(k*(k+1))**2
        fac=reduce(gcd,(v for row in nxt.values() for v in row),den)
        den//=fac
        data={ij:tuple(v//fac for v in row) for ij,row in nxt.items() if any(row)}
    trace=[0]*3
    for (i,j),(r,x,y) in data.items():
        assert data[j,i]==(r,x,-y)
        if i==j:
            for a,t in enumerate((r,x,y)): trace[a]+=t*n**(2-pop(i%4))
    assert trace==[den*n*n,0,0]
    print('sites',n,'entries',len(data),'den',den,flush=True)
    return data,den

def setup(n):
    data,den=state(n)
    R=defaultdict(list)
    for (i,j),(r,x,y) in data.items():
        if r: R[i].append((j,r*n**(2-pop(j%4))))
    @lru_cache(None)
    def canon(i,j):
        pairs=[((i>>(2*l))%4,(j>>(2*l))%4) for l in range(1,n+1)]
        order=sorted(range(n),key=pairs.__getitem__)
        s=1
        for a in range(n):
            for b in range(a):
                if pairs[a]==pairs[b] and (pop(pairs[a][0])+pop(pairs[a][1]))%2: return (0,0),0
                if pairs[a]<pairs[b]:
                    s*=(-1)**sum(pop(pairs[a][k])*pop(pairs[b][k]) for k in (0,1))
        return tuple(t%4+sum(pairs[v][k]<<(2*l+2) for l,v in enumerate(order)) for k,t in enumerate((i,j))),s
    def system(axis):
        keys={}
        for (i,j),row in data.items():
            if row[axis]:
                key,sg=canon(i,j)
                assert sg*data[key][axis]==row[axis]
                keys[key]=0
        arr=list(keys)
        A=[]
        for i,j in arr:
            out=defaultdict(int)
            for k,r in R[i]:
                key,s=canon(k,j)
                if s: out[key]+=s*r
            for k,r in R[j]:
                key,s=canon(i,k)
                if s: out[key]+=s*r
            for key,r in out.items():
                if r and key not in keys:
                    keys[key]=0
                    arr.append(key)
            A.append([(key,r) for key,r in out.items() if r])
        idx={key:t for t,key in enumerate(arr)}
        A=[[(idx[k],r) for k,r in row] for row in A]
        print('axis',axis,'size',len(A),'nonzero',sum(map(len,A)),flush=True)
        d=den*n*n
        rhs=[2*d*data.get(k,(0,0,0))[axis] for k in arr]
        piv={}
        for row,z in zip(A,rhs):
            a=dict(row)
            while a:
                i=min(a)
                if i not in piv:
                    piv[i]=(a,z)
                    break
                b,t=piv[i]
                c,e=a[i],b[i]
                a={j:e*a.get(j,0)-c*b.get(j,0) for j in a.keys()|b.keys()}
                z=e*z-c*t
                g=reduce(gcd,a.values(),abs(z)) or 1
                a={j:v//g for j,v in a.items() if v}
                z//=g
            else:
                assert z==0
        sol=[F() for k in arr]
        for i in sorted(piv,reverse=True):
            a,z=piv[i]
            sol[i]=(F(z)-sum(v*sol[j] for j,v in a.items() if j!=i))/a[i]
        assert all(sum(v*sol[j] for j,v in row)==z for row,z in zip(A,rhs))
        total=F()
        for (i,j),row in data.items():
            if row[axis]:
                key,s=canon(i,j)
                total+=s*row[axis]*sol[idx[key]]*n**(4-pop(i%4)-pop(j%4))
        # Expand to the full word basis and verify without orbit reduction.
        scale=1
        for v in sol: scale=scale//gcd(scale,v.denominator)*v.denominator
        S={}
        for perm in permutations(range(n)):
            def move(x):
                a=[x>>(2*j+2)&3 for j in range(n)]
                odd=[perm[j] for j,t in enumerate(a) if t in (1,2)]
                inv=sum(b<c for k,c in enumerate(odd) for b in odd[k+1:])
                return (x&3)+sum(t<<(2*perm[j]+2) for j,t in enumerate(a)),(-1)**inv
            move=lru_cache(None)(move)
            for (i,j),v in zip(arr,sol):
                if not v: continue
                x,s=move(i)
                y,t=move(j)
                z=s*t*v.numerator*(scale//v.denominator)
                assert S.setdefault((x,y),z)==z
        check=defaultdict(int)
        for (i,j),v in S.items():
            for k,r in R[i]: check[k,j]+=v*r*n**(pop(k%4))*n**(2-pop(i%4))//(n*n)
            for k,r in R[j]: check[i,k]+=v*r*n**(pop(k%4))*n**(2-pop(j%4))//(n*n)
        for key,row in data.items(): check[key]-=2*d*scale*row[axis]
        assert not any(check.values())
        direct=sum(row[axis]*S.get((i,j),0)*n**(4-pop(i%4)-pop(j%4)) for (i,j),row in data.items())
        assert direct==total*scale
        return total/(d*d)
    return system

for n in (1,2,3,4,5):
    calc=setup(n)
    vals=[calc(k) for k in (1,2)]
    if n==1: assert vals==[F(16,25)]*2
    print('information floor in 1e-9',*(int(10**9*t) for t in vals))
    J=sum(vals)/(2*F(16,25))
    print('per retained mode floor in 1e-9',int(10**9*J/(2*n+2)))
    assert J/(2*n+2)<F(5,18)
    if n==5:
        print('six-copy normalized floor in 1e-9',int(10**9*J/6))
