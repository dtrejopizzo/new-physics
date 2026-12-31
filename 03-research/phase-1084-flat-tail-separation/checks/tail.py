from fractions import Fraction as Q
a=Q(3,4)
for j in (1,2,8,64,512):
    d=Q(1,j)
    for n in (1,2,j,j*j,j**4):
        q=Q(1,4*n)
        u=d*d/256
        t=d/128
        b=q+u-Q(1,n)*u
        assert (n-1)*(q-u/n)+b==Q(1,4)
        assert b>=u and 16*t*t<=a*b
        assert Q(16,3)*(2*u+8*t*t/a)<=d*d
        h=min(Q(1),t/(4*b))
        gain=Q(8,9)*(t*h-2*b*h*h)
        assert gain>=min(t,t*t/b)/9
        assert gain>=min(d,n*d*d)/50000
    from math import isqrt
    M=(n+j*j-1)//(j*j)
    D=isqrt(M-1)+1
    assert (D-1)**2<M<=D**2 and q>u/M
    print(j,n,d*d,d,gain,M,3*D)
