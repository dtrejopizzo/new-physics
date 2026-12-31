from fractions import Fraction as F
from itertools import product

def action(word,ket,a,b):
    v={ket:F(1)}
    for j,create in reversed(word):
        w={}
        for n,x in v.items():
            for k,c in ((j,a[j]),(j+4,b[j])):
                bit=1<<k
                if bool(n&bit)==create:
                    continue
                m=n^bit
                w[m]=w.get(m,0)+x*c*(-1)**(bin(n&(bit-1)).count('1'))
        v=w
    return v

a=[F(3,5),F(5,13),F(7,25),F(9,41)]
b=[F(4,5),F(12,13),F(24,25),F(40,41)]
assert all(x*x+y*y==1 for x,y in zip(a,b))
gain=a[0]*a[1]*a[2]*a[3]
for h,r in product(range(16),(3,9,12,6,5,10)):
    word=[(i,True) for i in range(4) if r>>i&1]+[(i,False) for i in reversed(range(4)) if not r>>i&1]
    v=action(word,15-r+16*h,a,b)
    assert {m//16:x for m,x in v.items() if m%16==r and x}=={h:gain}
print("six orientations, 16 bath columns, gain",gain)
words=(3,9,12,6,5,10)
for k in range(-12,13):
    g=(k+4,0,k,0)
    q={r:sum(g[i] for i in range(4) if r>>i&1) for r in words}
    assert q[3]-q[12]==q[9]-q[6]==4
    if k==-2:
        assert q[5]==q[10]
    else:
        j=0 if k!=-4 else 2
        assert all((r^s)&(1<<j)==0 for r,s in product(words,repeat=2) if q[r]==q[s])
print("25 charge patterns")
lo,hi,mid=F(1,25),F(7,25),F(5,25)
assert (lo**2+hi**2)/2==mid**2
ratio=(lo+hi)/(2*mid)
for i,j in product(range(2),repeat=2):
    def channel(x):
        if i!=j:
            return (0,x,0)
        return (1-i*x*x,0,i*x*x)
    assert tuple((u+v)/2 for u,v in zip(channel(lo),channel(hi)))==tuple(x*(ratio if i!=j else 1) for x in channel(mid))
print("amplitude ratio",ratio,"risk floor",(1-ratio**2)**2)
