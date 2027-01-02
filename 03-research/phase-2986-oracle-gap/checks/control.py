from fractions import Fraction as Q
from math import factorial
pi=Q(22,7)
w=Q(3,5)
a=pi**2*w**2/36
assert w*a<Q(6,100)
assert pi**4*w**5/(4*5*180)<Q(46,1000)**2
assert (pi**2*w/3)**2<80*((1-a)*(1-2*a)*Q(31,100))**2
assert Q(2,5)*(1-pi**2*Q(2,5)**2/36)>Q(38,100)
assert Q(24,100)**2+Q(9,100)**2<Q(26,100)**2
assert Q(26,100)+Q(24,1000)+Q(7,1000)<Q(30,100)
assert Q(775,1000)**2>Q(6,10)
def lower(x):
    return sum(x**n/factorial(n) for n in range(21))
h,t=Q(16,1000),Q(16,1000)
assert 4/lower(45000*h*h/2)+4/lower(55000*t*t/2)<Q(1,20)
s=Q(997,1000)*Q(98,100)**3*Q(707,1000)/2
for L,D,edge in [(913,5,5),(838,210,70),(741,255,220)]:
    assert Q(edge,1000)**2>=8*w*{5:Q(4,10**6),210:Q(1,1000),255:Q(1,100)}[D]
    L=Q(L,1000)
    b=Q(775,1000)*Q(D+edge,1000)
    d=Q(31,1000)
    loss=2*d*d+2*b*d
    R=Q(1415,1000)*(t+h)/(s*(L-loss)**2-Q(1415,1000)*h)
    def upper(x): return int(100000*x)+1
    print('fixed floor',L-loss,'radius in 1e-5',upper(R))
    for rho in [Q(3,10),Q(0)]:
        gap=L-rho-Q(92,1000)
        z=Q(0)
        for _ in range(30):
            if z*(gap+z)<b*b:z+=Q(1,4)
            else:break
        assert z*(gap+z)>=b*b
        l=Q(0)
        for _ in range(30):
            m=(l+z)/2
            if m*(gap+m)<b*b:l=m
            else:z=m
        assert z*(gap+z)>=b*b
        regret=loss+max(z,rho+Q(49,100)-L)
        print('rho',rho,'contrast gap in 1e-5',upper(regret),'relative gain floor in 1e-5',int(100000*((L-loss)/(L-loss+regret))**2))
        dm=d/3
        bank=2*dm*dm+2*b*dm
        penalty=2*Q(1415,1000)*Q(29,1000)
        print('paid bank fraction in 1e-5',int(100000*((L-bank)**2-penalty/s)/(L-loss+regret)**2))
