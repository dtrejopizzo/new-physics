from fractions import Fraction as F
cases=0
for t in range(10,20):
    e=F(t,20)
    u=1/(2-e)
    g=[F(),F(),u*u,u,F(1)]
    dp=[F()]
    for n in range(1,21):
        dp=[max(dp[k-j]+g[j] for j in range(5) if 0<=k-j<len(dp)) for k in range(4*n+1)]
        for k,val in enumerate(dp):
            best=max(a+(b:=min(n-a,(k-4*a)//2))*u*u+min(b,k-4*a-2*b)*(u-u*u) for a in range(k//4+1))
            assert best==val
            d=4*n-k
            assert val<=n-d/(3+e/(1-e))
            if d==1: assert val==n-1+u
            if k==2*n and n%2==0: assert val==n*max(F(1,2),u*u)
            cases+=1
    print(e,'half independent',dp[40]/20,'pooled upper',1-2/(3+e/(1-e)))
print('budgets',cases)
