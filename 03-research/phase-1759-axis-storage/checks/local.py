from fractions import Fraction as F

def bounds(n):
    lo,hi=0,10**14
    while hi-lo>1:
        m=(lo+hi)//2
        z=F(m,10**14)
        if n*z+3*(n-1)*z*z<1:lo=m
        else:hi=m
    a,b=F(lo,10**14),F(hi,10**14)
    return (3*n*a*(1-a)**(n-1)/(1+3*a),
            3*n*b*(1-a)**(n-1)/(1+3*a))
def test(n,R,f):
    a,b=bounds(n)
    down=up=0
    for i in range(n):
        x=(f*n+(1-f)*abs(i-n//2))/R
        assert x<1
        term=y=F(1)
        for j in range(1,7):
            term*=-x/j
            y+=term
        down+=y-term
        up+=y
    return a*(down/n)**2,b*(up/n)**2

for fraction,lo in [(F(0),47546),(F(1,8),65543)]:
    for n in range(2,300):
        a,b=test(n,F(lo+1,100),fraction)
        if n==45:
            assert a>1 and test(n,F(lo,100),fraction)[1]<1
        else:assert b<1
    print('exposure',fraction,'first length 45; threshold x100 between',lo,lo+1)
x=F(150,656)
assert 3*F(299,300)**299*(1-x/2+x*x/6+F(1,300))**2<1
print('tail excluded n>=300')
