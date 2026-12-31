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
count=0
for n in range(1,5):
    N=2**n
    a={(x,x+N):1 for x in range(N)}
    for p in [F(1,5),F(1,4096),F(2,5)]:
        b=1-2*p
        def inner(A,B):
            return sum(v*B.get((i,j),0)*p**wt(j)*(1-p)**(n+1-wt(j)) for (i,j),v in A.items())
        def lower(seed):
            return {(i+t,j+t):F((7*i+3*j+seed)%11-5,7) for i in range(N) for j in range(N) if wt(j)==wt(i)+1 for t in (0,N)}
        for seed in range(3):
            W,L=lower(seed),lower(seed+3)
            J=sub(W,L)
            K=sub(mul(adj(J),a),mul(adj(a),J))
            def D(U):
                return sub(mul(U,K),mul(K,U))
            X,Y=adj(a),adj(a)
            X.update(adj(W))
            Y.update(adj(L))
            R=sub(X,Y)
            assert inner(K,K)==2*p*inner(R,R)
            assert inner(R,D(X))==-b*inner(R,R)
            assert inner(D(adj(a)),D(adj(W)))==0
            assert inner(D(adj(a)),D(adj(L)))==0
            assert inner(D(X),D(X))+inner(R,D(D(X)))==inner(D(X),D(Y))
            count+=1
assert 95**10>8*77**10 and 660**3>2**28
assert F(1,1024)+F(33,16*4096)<F(1,660)
assert 25**100<2**95*9**36*16**64
assert 12*F(9,25)-F(19,20)>F(10,3)
print(count,'graded pairs and exact power comparisons passed')
