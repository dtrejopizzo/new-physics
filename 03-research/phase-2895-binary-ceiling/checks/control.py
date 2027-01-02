from fractions import Fraction as F
S=10**21
G=100000
N,M=80000,20000
t=F('.195')
p,q,h,k=map(F,['.188','.192','.99314','.99'])
def masses(n,p):
    a=p.numerator;b=p.denominator-a
    m=(n+1)*a//(a+b)
    w={m:S}
    i=m
    while i:
        y=w[i]*i*b//((n+1-i)*a)
        if not y:break
        i-=1;w[i]=y
    i=m
    while i<n:
        y=w[i]*(n-i)*a//((i+1)*b)
        if not y:break
        i+=1;w[i]=y
    total=sum(w.values())
    return {j:v*S//total for j,v in w.items() if v*S>=total}
def table(target):
    if target:
        a,b=F('.1501')*p,F('.1501')*q
        c,d=[(F('.205')-F('.0349')*z)/(1-F('.1501')*z) for z in (p,q)]
    else:
        a,b=t*p*h,t*q*k
        c,d=t*h,t*k
    x,y=masses(N,a),masses(N,b)
    if not target:u,v=masses(M,c),masses(M,d)
    A=[0]*(G+1);B=A.copy()
    for i in x.keys()|y.keys():
        if target:u,v=masses(N-i,c),masses(N-i,d)
        X=x.get(i,0);Y=y.get(i,0)
        for j in u.keys()|v.keys():
            l=X*u.get(j,0);r=Y*v.get(j,0)
            if l+r:
                z=G*r//(l+r)
                A[z]+=l;B[z]+=r
    left=0;right=sum(B)
    assert max(S*S-sum(A),S*S-right)*10**10<S*S
    scores=[]
    for i in range(G+1):
        scores.append(i*left+(G-i)*right)
        left+=A[i];right-=B[i]
    return scores
src=table(False)
tar=table(True)
gap,i=max((a-b,i) for i,(a,b) in enumerate(zip(tar,src)))
err=F(4*(N+1)**2,S)
x=F(gap,G*S*S)
chi=N*4*F(3,10**9)**2/F('.028')
assert F('.1501')*p>F('.028')
leak=F(51,10**7)
assert chi/(1-chi)<4*leak**2
low=x-err-leak
high=x+err+leak+F(1,G)
assert high<F('.001476') and low>F('.001455')
print('grid index',i,'gap floor ppb',int(x*10**9))
print('fixed design deficiency ppb',int(low*10**9),int(high*10**9)+1)
