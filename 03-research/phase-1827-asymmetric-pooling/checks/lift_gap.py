"""Exact weighted inertia and full-triple slack certificate."""
from fractions import Fraction as F
from functools import reduce
from itertools import product
def audit(ts):
    n=len(ts)
    support=[sum(v<<(4*i) for i,v in enumerate(s)) for s in product((0,1,2,4,8,3,12),repeat=n)]
    def sign(x,k):
        return (-1)**(bin(x&((1<<k)-1)).count("1"))
    for imag in (0,1):
        piv={}
        gram={}
        weights={x:reduce(lambda a,i:a*{0:1,1:2,2:8}[bin((x>>4*i)&15).count("1")],range(n),1) for x in support}
        for x in support:
            for y in range(16**n):
                if bin(y).count("1")+1!=bin(x).count("1"):continue
                for i in range(n):
                    row={}
                    def put(a,b,v):
                        if imag and a==b:return
                        if a>b:
                            a,b=b,a
                            if imag:v=-v
                        row[a,b]=row.get((a,b),0)+v
                    for k in (4*i,4*i+2):
                        coef=1 if k==4*i else ts[i]
                        if x>>k&1:put(y,x^(1<<k),coef*sign(x,k))
                        if not y>>k&1:put(y^(1<<k),x,-coef*sign(y,k))
                    row={k:F(v) for k,v in row.items() if v}
                    for a,v in row.items():
                        d=gram.setdefault(a,{})
                        for b,w in row.items():
                            d[b]=d.get(b,0)+weights[x]*v*w/(1+ts[i]**2)
                    while row:
                        k=min(row)
                        c=row.pop(k)
                        if k not in piv:
                            piv[k]={j:v/c for j,v in row.items()}
                            break
                        for j,v in piv[k].items():
                            row[j]=row.get(j,0)-c*v
                            if not row[j]:del row[j]
        for a,b in gram:
            key=(a,b)
            gram[key][key]-=F(weights.get(a,0)+(weights.get(b,0) if a!=b else 0),16 if min(ts)==1 else 25)
        positive=0
        for k in sorted(gram):
            r=gram.pop(k)
            c=r.pop(k)
            assert c
            positive+=int(c>0)
            for a,v in r.items():
                d=gram[a]
                del d[k]
                if not v:continue
                for b,w in r.items():
                    if w:d[b]=d.get(b,0)-v*w/c
        assert positive==len(piv)==((10,9),(1044,1031))[n-1][imag]
        print(ts,imag,len(piv),positive)
from itertools import combinations_with_replacement
for n in (1,2):
    for ts in combinations_with_replacement([F(k,16) for k in range(12,17)],n):audit(ts)
grid=list(product(range(3),repeat=3))
def poly(t,f,x,a,ext,axis):
    w=min(t,2-t)**2 if ext else F(0)
    h=(t*t+w)/2
    e=t-h
    A=F(13,10)*t-F(3,10)*h+2*w
    B=F(13,10)*t-F(3,10)*h-w/2
    off=2*t-B
    L=(2*a*t-a*a*A+off)/2 if axis else off
    D=(a*a*w+(1-a)**2*t*t)/4*(x/3+13*x*x/15)
    cost=e*(17*x/60+47*x*x/50)+D
    s=1-f/3
    return (2*x*x+(1-x*x)*(s*s*L+4*f/3-2*f*f/9)
            -8*f*(1-f)/45-s*s*cost-3*e*x*x/50-2*(t+f)/3-(t+f)*(3-t-f)/300)
def certify(box,a,ext,axis,depth=0):
    def pt(i):
        return tuple(l+(r-l)*j/2 for (l,r),j in zip(box,i))
    v={i:poly(*pt(i),a,ext,axis) for i in grid}
    assert all(isinstance(z,F) for z in v.values())
    for d in range(3):
        for i in grid:
            if i[d]==1:
                v[i]=2*v[i]-sum(v[i[:d]+(k,)+i[d+1:]] for k in (0,2))/2
    if min(v.values())>=0:
        for i in product((0,2),repeat=3):
            t,f,x=pt(i)
            assert v[i]>0 or (t,f,x)==(0,0,0) or (t,f)==(2,1),(pt(i),v[i])
        return 1
    assert depth<15,(box,a,ext,axis,min(v.values()))
    d=depth%3
    l,r=box[d]
    mid=(l+r)/2
    return sum(certify(box[:d]+(part,)+box[d+1:],a,ext,axis,depth+1)
               for part in ((l,mid),(mid,r)))
for l,r,a in [(0,10,5),(10,13,5),(13,17,8),(17,20,10)]:
    box=((F(l,10),F(r,10)),(F(0),F(1)),(F(0),F(1)))
    print(l,r,a,"tenths, certified boxes",sum(certify(box,F(a,10),i,j)
          for i,j in product(range(2),repeat=2)))
assert 10*F(16,25)**2/32**2<F(1,100)
assert 10+F(1,4)*3*100*F(9,4)<180
assert 12*F(9,4)*(1+F(26,15))<74
for L,budget,power in [(180,160000,18),(5,7000,15)]:
    assert 4*100*min(L,10)+9*74*L<budget*F(4,5)
    radius=(F(81,5)/720)**2/(4*27*20*budget**2)
    assert radius>F(1,10**power)
    print("budget and radius",budget,radius)
