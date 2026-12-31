from fractions import Fraction as Q
count=0
for i in range(1,20):
    r=Q(i,20)
    a,c=(1+r)/2,(1-r)/2
    q=c*c
    for j in range(1,20):
        t=Q(j,20)
        M=1+r*r
        U=t*(1-r*r)
        k=(M+U)/(M+U+2*r)
        d=2*a*k-a
        p=a*d
        rho=a*(q-d*d)/(r*d)
        assert 0<rho<1 and p>q
        assert c*(a-d)*t==p-q
        def det(x):
            return (p-q*rho)*(q-p*rho)-p*q*(1+rho)**2*x*x
        assert det(t)==0 and det(t/2)>0 and det((1+t)/2)<0
        assert d*p-a*q==rho*(d*q-a*p)
        assert 2*(p-q)==(1-k)*U
        count+=1
print("exact parameter pairs",count)
assert (Q(5)+1)/10==Q(3,5)
print("coarse control limiting success",Q(3,5))
