"""Affine traffic tests and degree-(14,15) Bernstein certificate."""
from pathlib import Path
scope={}
source=Path(__file__).with_name("regular.py")
exec(compile(source.read_text(),str(source),"exec"),scope)
globals().update({k:v for k,v in scope.items() if not k.startswith("_")})
def solve(x,y,odd,U):
    diag=[1,1,1,F(1,4),F(1,4),1,F(1,4),F(1,4),F(1,16)]
    n=5 if odd else 9
    A=[[F(diag[i]*(i==j)) for j in range(n)] for i in range(n)]
    for k,q in enumerate([x,y]):
        l,z,c=([F(0)]*9 for _ in range(3))
        l[1+k],l[5],l[7-k]=-1,-1,1
        z[8],z[6+k],z[3+k]=F(1,2),-F(1,2),-F(1,2)
        c[4-k],c[0],c[2-k]=1,-1,-1
        R=[v[:n] for v in [l,z,c]]
        T=mul(mul(list(zip(*R)),U[odd][k]),R)
        A=plus(A,T,q/(2*(1-q)))

    return inv(A)[0],inv.det
A=plus(base,cross)
def setup2(lo,r):
 G,K=gram(64*(1-lo)/lo)
 inv(plus(K,[[F(i==j,200) for j in range(3)] for i in range(3)]))
 B=plus(plus(G,K),[[F(i==j,100) for j in range(3)] for i in range(3)])
 T=plus(A,B,-1)
 inv(T)
 U=[[inv(A),inv(plus(B,T,r))]]*2
 return T,U
def val(x,y,r,T,U):
 g,c=F(5,18)*(4-x-y),0
 den=((1-x)*(1-y))**12*(1-y)
 for odd in (0,1):
    z,d=solve(x,y,odd,U)
    den*=d*d
    z=z+[0]*(9-len(z))
    h=[z[6]-z[5]-z[2],(z[8]-z[7]-z[4])/2,z[3]-z[0]-z[1]]
    w=mul(U[0][1],list(zip(h)))
    c+=y/(4*(1-y))*mul(mul(list(zip(*w)),T),w)[0][0]
    g-=z[0]/2
 fee=F(1,25)
 return [den*(g+(r-b)*c+fee*(b*y*(1-y)-x*(1-x))) for b in (0,1)]
def certify(a,b):
    l,h=F(a,100),F(b,100)
    r=F(1,3)
    T,U=setup2(l,r)
    data=[[val(l+(h-l)*F(i,15),F(j,16),r,T,U) for j in range(16)] for i in range(15)]
    J=inverse(14)
    for k in [0,1]:
        M=mul(mul(J,[[z[k] for z in row] for row in data]),list(zip(*inverse(15))))
        u,v=F(7,17),F(11,19)
        vec=lambda t:[comb(14,i)*t**i*(1-t)**(14-i) for i in range(15)]
        assert mul(mul([vec(u)],M),list(zip([comb(15,i)*v**i*(1-v)**(15-i) for i in range(16)])))[0][0]==val(l+(h-l)*u,v,r,T,U)[k]
        leaves=check(M,5)
        print('strip',l,h,'endpoint',k,'leaves',leaves)
        assert leaves
for a,b in [(94,97),(97,99),(99,100)]:certify(a,b)
x=1-F(3,500)
y=F(3,10)
assert F(99,100)<=x<1
assert 1+50*x+51*y==66 and 4*51-66==2*69
assert y*(1-y)==F(21,100)
assert 50*x*(1-x)-y*(1-y)==F(441,5000)
print("69-copy example: full cross fraction, spare flag mass",F(441,5000))
r=F(1,3)
T,U=setup2(F(47,50),r)
x,y=F(999,1000),F(1,10)
den=((1-x)*(1-y))**12*(1-y)
for odd in (0,1):
    den*=solve(x,y,odd,U)[1]**2
assert val(x,y,r,T,U)[0]+den*x*(1-x)/25<0
print("single worst-endpoint price fails even at zero fee")
