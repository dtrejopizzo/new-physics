from fractions import Fraction as F
# Two readouts on distinct axes of a qubit. Rational support controls.
for a in range(1,16):
    for b in range(1,16):
        d=F(a,a+b)
        assert a*a/d+b*b/(1-d)==(a+b)**2
        for i in range(1,20):
            x=F(i,20)
            assert a*a/x+b*b/(1-x)-(a+b)**2 == (a-(a+b)*x)**2/(x*(1-x))
# Half X and half Z, with matching transpose on spectator.
for n in range(1,101):
    eps=F(1,n)
    residual_one=eps*F(2,4)
    assert 2*(2*residual_one)==2*eps
    assert 2*eps <= 1 or n==1
# Normal states on end intervals, multiplication by t.
for n in range(1,101):
    h=F(1,2*n)
    second=h*h/3-h/2+F(1,2)
    assert second-F(1,4)==F(1,4)-h/2+h*h/3 < F(1,4)
print('4275 scalar dual controls, 100 spectator and 100 continuous moment controls')
