from fractions import Fraction as Q
for k in (1,4,12,32):
    a=Q(1,2**k)
    b=a/2
    w=1/(1+a)
    v=1/(1+b)
    D=(w*a+v*b)/(w+v)
    for s in (a,Q(1),1/a):
        R=lambda x:s/(s+x)
        T=R(D)
        gap=(w*R(a)+v*R(b))/(w+v)-T
        u=w*(s+a)/((w+v)*(s+D))
        assert 4*T*gap==4*u*(1-u)*(R(a)-R(b))**2>0
        if s==a:
            print(k,4*T*gap)
