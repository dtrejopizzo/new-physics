from fractions import Fraction as F
tau,h,a,v,u=map(F,['.195','.99','.79','.14','.055'])
b=a*F('.19'); e=F(1,10**9)
assert (1-h)**2*u/(4*v)<h*(1-h)
S=10**22
def masses(n,p):
    i,j=p.numerator,p.denominator-p.numerator
    m=(n+1)*i//(i+j)
    w=[0]*(n+1)
    w[m]=S
    for k in range(m,0,-1):
        w[k-1]=w[k]*k*j//((n-k+1)*i)
    for k in range(m,n):
        w[k+1]=w[k]*(n-k)*i//((k+1)*j)
    return w,sum(w)
def tv(n,p):
    x,s=masses(n,p)
    y,t=masses(n,p*h)
    d=F(sum(abs(i*t-j*s) for i,j in zip(x,y)),2*s*t)
    err=F(n*(n+1),S)
    return d-err,d+err
for n,m in [(80000,20000),(80000,55000),(60000,40000)]:
    low=tv(n,b)[0]-2*n*e
    up=tv(m,tau)[1]
    gap=(low-up)/2
    print('signals pilots',n,m,'ppm target floor, pilot ceiling, error floor',int(low*10**6),int(up*10**6)+1,int(gap*10**6))
    assert gap>F('.003845')
    if n==80000 and m==20000:
        assert gap>F('.08784')
        extra=tau*(1-h)*(1+F('1.181'))/2
        assert F('1.181')**2>1+u/v
        need=(2*gap-2*F('.003845'))/extra
        print('extra arbitrary weak signal rows needed at least',int(need)+1)
        k=0
        while 1-(1-up)*(1-extra)**k < low-2*F('.003845'):
            k+=1
        print('coupled-path lower bound',k)
