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
h={(0,1):1,(2,3):1}
f={(0,2):1,(1,3):1}
K=sub(mul(adj(h),f),mul(adj(f),h))
Z={(j,j):(-1)**j for j in range(4)}
assert comm(h,K)==mul(Z,f)
assert comm(adj(h),K)==mul(Z,adj(f))
a,c=F(3,4),F(1,4)
for i in range(1,50):
    p=F(i,100)
    rho={(j,j):p**wt(j)*(1-p)**(2-wt(j)) for j in range(4)}
    assert not comm(rho,K)
    b=1-2*p
    lam=p/16
    assert 12*lam*(1-p)/p<=1
    assert 0<lam*(a-c)/2<lam*a/2
    assert -lam*c*b/4<0
print('two exchange identities and 49 thermal parameter cases passed')
