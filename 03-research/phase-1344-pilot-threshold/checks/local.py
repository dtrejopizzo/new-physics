from fractions import Fraction as F
for c in (F(0), F(1,8), F(1)):
    a,b=F(7,2)+2*c,F(7,2)-2*c
    assert (a+b)**2+2*(a*a+b*b)==98+16*c*c
for t in (16,32,64):
    n=t**8
    for w in (F(1,64),F(1,t**2),F(1,t**6)):
        A=n*w
        m=n*w
        B=m*w
        assert n*B==A*A
        print('n',n,'w',w,'scale term in pilots',m,'effective pilots',B)
for j in range(1,65):
    u=F(j,64)
    a=F(1,16)
    b=a*(1+u/2)
    r=F(1,8)
    z=F(3,2)*r
    y=z*a/b
    assert r<=y<=z<=2*r and y*b==z*a and b*b-a*a<=2*a*a*u
