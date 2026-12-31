from fractions import Fraction as F
from math import factorial
from secrets import randbits
R=10**45
def atan(q):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(40))
pi=F(round((16*atan(5)-4*atan(239))*R),R)
def poly(w,offset,odd):
    return [round(R*(-1)**(i//2)*w**i/factorial(i+offset)) if i%2==odd else 0 for i in range(81)]
q=poly(pi/2,2,0)
basis=[[R]]+[poly(pi*k,0,j) for k in (1,2) for j in (0,1)]
def product(a,b):
    h=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            h[i+j]+=x*y
    return [round(F(x,R)) for x in h]
weighted=[product(q,b) for b in basis]
def integral(poly,l,r):
    # Multiply by cell-independent scale R, integrate in x=2u.
    def prim(x):
        s=0
        for i in range(len(poly),0,-1):
            s=x*(s+F(poly[i-1],i))
        return s
    return round(prim(r)-prim(l))
def system(L,j,n):
    pts=[F(2*(j*n+i),L*n)-1 for i in range(n+1)]
    return [[integral(w,l,r) for l,r in zip(pts,pts[1:])]+
            [round(F(2,5)*integral(b,pts[0],pts[-1]))]
            for b,w in zip(basis[:L],weighted[:L])]
def solve(M):
    A=[list(map(F,row)) for row in M]
    for j in range(len(A)):
        d=A[j][j]
        A[j]=[t/d for t in A[j]]
        for i in range(len(A)):
            if i!=j:
                A[i]=[t-A[i][j]*s for t,s in zip(A[i],A[j])]
    return [row[-1] for row in A]
def det(M):
    if not M: return 1
    return sum((-1)**i*v*det([row[:i]+row[i+1:] for row in M[1:]]) for i,v in enumerate(M[0]))
def make(L):
    table=[]
    for j in range(L):
        M=system(L,j,L)
        weights=solve(M)
        for row in M:
            assert sum(a*b for a,b in zip(row,weights))==row[-1]
        assert min(weights)>0 and max(weights)<1
        table.extend(round(t*2**32) for t in weights)
    return table
tables=[make(L) for L in (5,3,1)]
def thin(port,tick,draw=randbits):
    if port is None: return 0
    if not 0<=port<3 or not 0<=tick<len(tables[port]): raise ValueError
    return (1,6,9)[port]+tick//(5-2*port) if draw(32)<tables[port][tick] else 0
if __name__=='__main__':
    for port,L in enumerate((5,3,1)):
        print(L,tables[port])
        for n in range(1,L):
            M=system(L,0,n)[:n+1]
            print(L,n,abs(det(M))*10**30//R**(n+1))
            assert abs(det(M))*10**30>R**(n+1)
        for j in range(L):
            M=system(L,j,L)
            D=det([row[:-1] for row in M])
            for k in range(L):
                B=det([row[:k]+[row[-1]]+row[k+1:-1] for row in M])
                assert min(abs(B),abs(D-B))*10**30>R**L and 0<F(B,D)<1
        for t,w in enumerate(tables[port]):
            assert thin(port,t,lambda _:w-1)==(1,6,9)[port]+t//L
            assert thin(port,t,lambda _:w)==0
    assert thin(None,None)==0
    print('determinant and threshold checks passed')
    from math import isqrt
    def up(x):
        return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
    c,a,S=F(2,5),F(4,5),114
    eps=24*(F(22,7)**2/32)**9+F(22,7)/9000+F(1,10**8)
    assert 2*eps/c<F(5,1000)
    gain=(2*eps+up((c+2*eps)/100000))/c/a
    t=F(8,21)
    lam=(3+t+up((3+t)**2-8))/2
    scale=up(lam*45/29)
    rms=scale*up(S*(c+2*eps)/(a*2222)+(2*eps*up(F(S))+up(F(2))*F(22,7*4096))**2)+gain+up(t*F(2,10**8))/a
    risk=((1+F(21,800))*rms+F(25,10000))**2+2/F(27,10)**8
    print('upper millionths',-(-risk*10**6//1))
    assert risk<F(1,8)
