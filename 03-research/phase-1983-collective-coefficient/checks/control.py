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
    for s in (2,3,5):
        p=F(1,1+s*s)
        b=1-2*p
        c=2*p*(1+s)**2
        d=[1-b*b+c*F(1,4**j) for j in range(n)]
        S=sum(1/h for h in d)
        opt=[b/h/(1+b*b*S) for h in d]
        assert (1-b*sum(opt))**2+sum(h*z*z for h,z in zip(d,opt))==1/(1+b*b*S)
        assert all(h*z==b*(1-b*sum(opt)) for h,z in zip(d,opt))
        for u in [opt,[F((-1)**j,j+1) for j in range(n)]]:
            N=2**(n+1)
            def inner(A,B):
                return sum(t*B.get((i,j),0)*p**wt(j)*(1-p)**(n+1-wt(j)) for (i,j),t in A.items())
            def lower(j,t):
                return {(x-2**j,x):t for x in range(N) if x & (1<<j)}
            J=lower(n,F(1,2))
            X={}
            A={}
            for j in range(n):
                X.update(adj(lower(j,2**j)))
                A.update(lower(j,u[j]/2**j))
            K=sub(mul(adj(J),A),mul(adj(A),J))
            def D(M):
                return sub(mul(M,K),mul(K,M))
            r=inner(adj(J),adj(J))
            Y=D(X)
            assert inner(K,K)==2*p*r*sum(z*z/4**j for j,z in enumerate(u))
            assert inner(Y,D(adj(J)))==0
            assert inner(Y,adj(J))==-b*sum(u)*r
            assert inner(Y,Y)==r*((1-b*b)*sum(z*z for z in u)+b*b*sum(u)**2)
            count+=1
assert (1+sum(F(9,16+90*F(1,4**j)) for j in range(5)))**5>2**7
print(count,'block tangent cases, 12 rational minimizers and five-site power check passed')
