from fractions import Fraction as Q
for d in (4,16,64,256):
    a=Q(1,d*d)
    b=Q(1,d**3)
    for s in (0,Q(1,2),Q(9,10)):
        x=s*b
        det=(1+a)*(1+b)-x*x
        g=1-(1+b)/det
        assert g/(1-g)==a-x*x/(1+b)
        short=a-x*x/b
        assert 0<short<=g/(1-g)<=a
        for z in (Q(1,d),Q(1),Q(d)):
            assert 1/(short+z)-1/(a+z)==(a-short)/((short+z)*(a+z))
        assert a*b-x*x<=2*a*b
        assert a*(1+b)**2+b*x*x-2*x*x*(1+b)==a*(1+b)**2-(2+b)*x*x
    print(d,'compression, resolvent and exchange controls')
