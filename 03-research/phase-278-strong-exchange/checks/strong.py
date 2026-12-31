from fractions import Fraction as F
for c,g,t,bound in [('.9','.2','.2','1.0009'),('.999','.9','.7','1.0572')]:
    c,g,t,bound=map(F,(c,g,t,bound))
    A=(3-c)/2
    B=(1+3*c)/2-c*c
    f=((1-g*g)/(1-c*g)+(1-g*g+3*t*(1+g)/2)/(1+c*g+t/2))/(2+t)
    assert (f-1)*(2+t)*(1-c*g)*(1+c*g+t/2)==-2*(1-c*c)*g*g+t*g*(A-B*g)-(1-c*g)*t*t/2
    assert f>bound
    print('contrast',c,'trace ratio',f)
for n in [841,842]:
    c=F(n,1000)
    assert (17*c*c-6*c-7>0)==(n==842)
