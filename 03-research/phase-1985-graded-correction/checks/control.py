from fractions import Fraction as F
def wt(x):
    return bin(x).count("1")
def adj(A):
    return {(j,i):v for (i,j),v in A.items()}
def mul(A,B):
    out={}
    for (i,j),v in A.items():
        for (k,l),u in B.items():
            if j==k:
                out[i,l]=out.get((i,l),0)+v*u
    return {t:v for t,v in out.items() if v}
def sub(A,B):
    return {t:A.get(t,0)-B.get(t,0) for t in set(A)|set(B) if A.get(t,0)!=B.get(t,0)}
def scale(A,z):
    return {k:v*z for k,v in A.items() if v*z}
def comm(A,B):
    return sub(mul(A,B),mul(B,A))
count=0
for h in range(1,5):
    N=2**(h+2)
    def flip(j):
        return {(x-2**j,x):1 for x in range(N) if x & (1<<j)}
    def K(B):
        return sub(mul(adj(B),flip(0)),mul(adj(flip(0)),B))
    B=flip(h+1)
    L={k:v for j in range(1,h+2) for k,v in scale(flip(j),F(1,2**j)).items()}
    def T(Q):
        return comm(adj(L),K(Q))
    for p in (F(1,2),F(9,20),F(1,5)):
        b=1-2*p
        def dot(A,C):
            return sum(t*C.get((i,j),0)*p**wt(j)*(1-p)**(h+2-wt(j)) for (i,j),t in A.items())
        terms=[T(B)]
        for j in range(1,h+1):
            Z={(i,i):1-2*bool(i&(1<<j)) for i in range(N)}
            R=sub(T(mul(Z,B)),mul(Z,T(B)))
            assert R==scale(mul(adj(flip(j)),K(B)),F(2,2**j))
            assert all(dot(R,P)==0 for P in terms)
            assert dot(R,R)==2*(1-b*b)*F(1,4**j)*dot(adj(B),adj(B))
            terms.append(R)
            count+=1
def cost(h):
    return F(2,3*4**h)+sum(F(2,4**j+2) for j in range(1,h+1))
assert cost(2)==F(35,72)
assert all(cost(h+1)<cost(h) for h in range(20))
print(count,'commutator and orthogonality cases, 20 decreasing costs and two-site value passed')
