from fractions import Fraction as F
for b in [F(1,4),F(1,2),F(3,4)]:
    h=(1-b)/16
    w=2*b*(1-b)
    v=w+h*(1-2*b)
    p=b*b+b*h
    assert p+v+(1-b)*(1-b-h)==1
    for x in [F(-1,32),F(0),F(1,32)]:
        # average pure +/- X packets in a bath with X coherence x
        z=F(1,3)
        d=sum((1+j*z)/2*(b-j*x)*(b+j*x+h) for j in [-1,1])
        assert d==p-x*x-h*x*z
    for a in [F(1,3),F(1,2),F(2,3)]:
        B=(v/a+w/(1-a))/h**2
        assert (B*h*h-v-w)**2-4*v*w==(v*(1-a)/a-w*a/(1-a))**2
        separate=2*(v/(a/2)+w/((1-a)/2))/h**2
        assert separate==2*(2*B)
    print(b,w,v,'OK')
