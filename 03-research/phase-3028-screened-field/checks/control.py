from fractions import Fraction as F
E=F('2.38e-11')
lo,hi=153000,157000
assert lo**2*E<F('.56')<F('.58')<hi**2*E
tau=F('3e-7')
g=F('.12')
d=200
H=50
pi=F(22,7)
want=F('.97')*lo*2*F('3.139')*E/tau
screen=g*4*H**2/d**2
# split each half plateau into [0,d] and 9 doubling intervals
assert hi/2<d*2**9
bare=2*g*10
assert want>70 and want>2300*screen and want>29*bare
K=6
Q=F('.541')/lo*K*pi*g*g/d*(tau/E)**2
for kind,c in [('screened',F(2*H**2,d**2)),('bare',F(1))]:
    D=Q*c*c
    s=1-D/2
    assert s>0
    print(kind,'s lower ppm',s*10**6//1,'Fisher factor upper ppm',10**6/(s*s)//1+1)
    for n in [27500,50000]:
        a=F(1,8)
        lower=4/(24/a**2+2*n/(1-a*a))
        upper=4/(100000*s*s)
        ratio=upper/lower
        print(n,'risk ratio upper ppm',ratio*10**6//1+1)
        if kind=='screened':
            assert ratio<(F('.59') if n==27500 else F('1.05'))
        else:
            assert ratio<3
        assert s>(F('.994040') if kind=='screened' else F('.618606'))
        assert ratio<{'screened':{27500:F('.580995'),50000:F('1.043635')},'bare':{27500:F('1.500205'),50000:F('2.694805')}}[kind][n]
