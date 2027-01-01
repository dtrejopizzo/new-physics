from math import isqrt
from fractions import Fraction as F
S=1<<96
L=256
# cos and sin at one grid step
a=0
for _ in range(6):
    a=isqrt(S*(S+a)//2)
b=isqrt(S*S-a*a)
C=[S]
y=0
for _ in range(64):
    x=C[-1]
    C.append((x*a-y*b)//S)
    y=(y*a+x*b)//S
C[64]=0
C=C+[-x for x in C[-2:0:-1]]
C=C+[-x for x in C]
assert len(C)==256 and all(C[i]==C[-i] for i in range(L))
def angle(x,y):
    if y<0:return -angle(x,-y)%L
    return max(range(129),key=lambda j:x*C[j]+y*C[j-64])
# A packed bivariate probability polynomial, denominator S per lane.
B=224
def kernel(m,eta):
    side=m//2+1
    D=side**2
    mask=(S-1)*((1<<(B*D))-1)//((1<<B)-1)
    t=[S*z//9000 for z in (8999,1,9,8991)]
    def scale(x,p):
        return (x*p>>96)&mask
    directions=[angle(2*(j%side)-m//2,2*(j//side)-m//2) for j in range(D)]
    radii=[(2*(j%side)-m//2)**2+(2*(j//side)-m//2)**2 for j in range(D)]
    out={}
    for i in range(129):
        for start in range(2):
            u,v=(S,0) if start==0 else (0,S)
            for j in range(m):
                h=B*(side if j%2 else 1)
                p=(C[i-64] if j%2 else C[i])*eta//100
                low=(S-p)//2-10**8
                high=(S+p)//2-10**8
                f=scale(u,t[0])+scale(v,t[2])
                g=scale(u,t[1])+scale(v,t[3])
                r=scale(f,S//2)
                u=r+(r<<h)
                v=scale(g,max(0,low))+(scale(g,max(0,high))<<h)
            for end,z in enumerate((u,v)):
                raw=z.to_bytes(D*28,'little')
                for j in range(D):
                    mass=int.from_bytes(raw[28*j:28*j+28],'little')
                    r=radii[j]
                    if r not in out:out[r]=[[0]*L for _ in range(4)]
                    row=out[r][2*start+end]
                    k=(directions[j]-i)%L
                    row[k]+=mass
                    if i not in (0,128):row[-k%L]+=mass
    for start in (0,2):
        total=sum(sum(rows[start])+sum(rows[start+1]) for rows in out.values())
        assert 0<=S*L-total<=S*L//10**15
    return out
def mul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return ((a*e+b*g)//S,(a*f+b*h)//S,(c*e+d*g)//S,(c*f+d*h)//S)
def add(A,B):return tuple(a+b for a,b in zip(A,B))
def step(n):
    v=F(899,900)**n
    return tuple(int(S*x) for x in ((9+v)/10,(1-v)/10,9*(1-v)/10,(1+9*v)/10))
O=(0,)*4
I=(S,0,0,S)
FJ=[92-abs(j) for j in range(-91,92)]
def damp(k):
    return F(sum(x*y for x,y in zip(FJ,FJ[k:])),sum(x*x for x in FJ))
def calc(m,data,r2):
    bins=[[0]*L for _ in range(4)]
    z=[0]*4
    for r,rows in data.items():
        for j,row in enumerate(rows):
            if r<r2:z[j]+=sum(row)
            else:bins[j]=[x+y for x,y in zip(bins[j],row)]
    z=tuple(x//L for x in z)
    assert all(row[i]==row[-i] for row in bins for i in range(L))
    def moment(k):
        a=tuple(sum(x*C[i*k%L] for i,x in enumerate(row))//(L*S) for row in bins)
        Z=step(12)
        A=O
        for i in range(288//m):
            A=add(mul(A,step(m)),mul(Z,a))
            Z=mul(Z,z)
        u,v,w=I,O,O
        for _ in range(333):
            u,v,w=mul(u,Z),add(mul(u,A),mul(v,Z)),add(w,mul(v,A))
        return F(9*(w[0]+w[1])+w[2]+w[3],10*S)
    coeff=[F(0)]+[moment(k)*damp(k)**2 for k in range(1,m+1)]
    assert all(abs(a)<=1 for a in coeff)
    def tail(j):
        series=sum(coeff[k]*F(C[(j*k-64)%256],k*S) for k in range(1,m+1))
        return 1-F(j,128)-2*series/pi
    return [(1-moment(0))/2,1-coeff[1]]+[tail(j) for j in (8,16,32,64)]

def atan_bounds(q):
    t=sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(18))
    return t,t+F(1,37*q**37)
a,b=atan_bounds(5)
c,d=atan_bounds(239)
pi=F(3141592653589793238,10**18)
assert pi<16*a-4*d<16*b-4*c<pi+F(1,10**18)
assert a>0
print("All endpoints in 1e-10 units")
for eta,cut in [(100,1092),(97,1012)]:
    print("efficiency percent",eta,"squared threshold",cut)
    results=calc(72,kernel(72,eta),cut)
    for name,r in zip(("half fallback","cosine loss","11.25 deg","22.5 deg","45 deg","90 deg"),results):
        x=r*10**10//1
        print(name,x-10,x+11)
    assert results[-1]+F(1,10**9)<4*F(18929,10**9)
