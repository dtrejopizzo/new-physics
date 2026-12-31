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
def comm(A,B):
    return sub(mul(A,B),mul(B,A))
def scale(A,z):
    return {k:v*z for k,v in A.items() if v*z}
count=0
for n in range(1,4):
    N=2**n
    def flip(j):
        return {(i-2**j,i):1 for i in range(4*N) if i & (1<<j)}
    a,c=flip(n),flip(n+1)
    L=scale(flip(0),F(1,2))
    Z={(i,i):1-2*bool(i&N) for i in range(4*N)}
    def K(H,f,w):
        return scale(sub(mul(adj(H),f),mul(adj(f),H)),F(1,w))
    for p in (F(1,2),F(9,20),F(49,100),F(1,5)):
        b=1-2*p
        def inner(A,B):
            return sum(t*B.get((i,j),0)*p**wt(j)*(1-p)**(n+2-wt(j)) for (i,j),t in A.items())
        def sq(A):
            return inner(A,A)
        for seed in range(4):
            J={(i+t,j+t):F((3*i+7*j+seed)%11-5,9) for i in range(N) for j in range(N) if wt(j)==wt(i)+1 for t in range(0,4*N,N)}
            R=K(J,c,2)
            T=comm(adj(L),R)
            H=sub(J,scale(mul(Z,J),b))
            left=comm(adj(sub(L,scale(a,-1))),K(H,c,2))
            A=sub(T,scale(mul(Z,T),b))
            B=scale(mul(comm(adj(a),Z),R),b)
            assert not sub(left,sub(A,B))
            assert inner(A,B)==0
            assert sq(A)==(1-b*b)*sq(comm(adj(L),K(J,a,1)))/4
            assert sq(B)==b*b*(1-b*b)*sq(adj(J))/2
            count+=1
assert (1-F(17,40))**2>F(1,4)
print(count,'two-site tangent decompositions and denominator test passed')
