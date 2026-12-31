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
        def sq(A):
            return sum(v*v*p**wt(j)*(1-p)**(n+1-wt(j)) for (i,j),v in A.items())
        for seed in range(3):
            J={(i+t,j+t):F((7*i+3*j+seed)%11-5,7) for i in range(N) for j in range(N) if wt(j)==wt(i)+1 for t in (0,N)}
            J={t:v for t,v in J.items() if v}
            K={t:b*v for t,v in sub(mul(adj(J),a),mul(adj(a),J)).items()}
            assert all(wt(i)==wt(j) for i,j in K)
            r=sq(adj(J))
            assert p*r==(1-p)*sq(J)
            assert sq(K)==2*p*b*b*r
            C=sub(mul(a,K),mul(K,a))
            assert C=={(i,j):(-b if i<N else b)*v for (i,j),v in J.items()}
            assert sq(adj(sub(J,{t:-v for t,v in C.items()})))==(1-b*b)*r
            count+=1
assert 5**10>2**23 and 4096**4<2*4095**4 and F(20,7)<F(26,9)
assert 12*4095<=65536 and 8*4096<=65536
assert F(4,5)+2*F(3,5)*F(8,5)/32==F(43,50)
for n in range(1,101):
    for g in range(10):
        sites=list(range(n-g,0,-g-1))
        assert len(sites)==n//(g+1)
        assert all(i+g<=n for i in sites)
print(count,'graded operators, 1000 schedules and exact power comparisons passed')
