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
def single(price):
    E=[edge(i,j,k) for i,j in [(1,5),(5,1)] for k in range(3)]
    for i,j in product(range(6),repeat=2):
        expected=(base if i//3==j//3 else cross)[i%3][j%3]
        assert dot(E[i],E[j])==F(8,25)*expected
    rows=[]
    for a,x,y in product((0,),W,range(256)):
        if tuple(((y>>k)&1)-((x>>k)&1) for k in (1,3,5,7)) not in [(-1,0,1,0),(1,0,-1,0)]:continue
        if tuple(bits(y&(5<<k))-bits(x&(5<<k)) for k in (0,4))!=((-1,0) if not a else (0,-1)):continue
        d=D(x,y,[a,a+2])
        if d:rows.append((x,d))
    T=[[dot(d,e)+(price/W[x] if i==j else 0) for j,(_,e) in enumerate(rows)] for i,(x,d) in enumerate(rows)]
    B=[[dot(d,e) for _,e in rows] for d in E]
    L=mul(mul(B,inv(T)),list(zip(*B)))
    G=[[(dot(d,e)-L[i][j])/F(8,25) for j,e in enumerate(E)] for i,d in enumerate(E)]
    return G
def setup2(lo,r):
 G,K=gram(20*(1-lo)/lo)
 S=single(20*(1-lo)/lo)
 H=[row[:3] for row in S[:3]]
 J=[row[3:] for row in S[:3]]
 L=[row[3:] for row in S[3:]]
 H=plus(H,mul(mul(J,inv(plus(A,L,-1))),list(zip(*J))))
 B=plus(H,[[F(i==j)*F(t,10000) for j in range(3)] for i,t in enumerate([90,120,1])])
 inv(plus(B,H,-1))
 inv(plus(B,plus(G,K),-1))
 inv(plus(B,plus(G,K,-1),-1))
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
 fee=F(1,16)
 return [den*(g+(r-b)*c+fee*(b*y*(1-y)-x*(1-x))) for b in (0,1)]
def certify(a,b):
    l,h=F(a,100),F(b,100)
    r=F(0)
    T,U=setup2(F(948,1000),r)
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
for a,b in [(F(474,5),100)]:certify(a,b)
def low():
    U=[[inv(A)]*2]*2
    def gap(x,y):
        z,d=solve(x,y,0,U)
        w,e=solve(x,y,1,U)
        return (F(5,18)*(4-x-y)-(z[0]+w[0])/2)*d*e*((1-x)*(1-y))**6
    h=F(237,250)
    J=inverse(7)
    M=mul(mul(J,[[gap(h*i/8,h*j/8) for j in range(8)] for i in range(8)]),list(zip(*J)))
    leaves=check(M,10)
    print('low square leaves',leaves)
    assert leaves
low()
