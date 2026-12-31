from fractions import Fraction as F
count=0
for j in range(13):
    u=F(j,12)
    c,s=(1-u*u)/(1+u*u),2*u/(1+u*u)
    if c<s:
        continue
    g=2*c*s
    for i in range(-6,7):
        for k in range(-6,7):
            x,z=F(i,6),F(k,6)
            if x*x+z*z>1:
                continue
            T=X=Z=0
            for b in (-1,1):
                a,d=c*c*(1+b*z)/2,s*s*(1-b*z)/2
                for r in (-1,1):
                    p=(c+r*b*s)**2/2
                    T+=p*(a+d)
                    X+=p*c*s*x
                    Z+=p*r*(a-d)
            assert (T,X,Z)==(1,g*x,g*z)
            count+=1
print(count,'exact transfer cases')
