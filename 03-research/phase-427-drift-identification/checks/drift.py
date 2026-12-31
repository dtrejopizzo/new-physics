from fractions import Fraction as F
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(x,y): return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def scale(x,t): return tuple(a*t for a in x)
one=(1,0)
# Rational point on unit circle, test branch cancellation algebra.
for t in (F(-3,7),F(1,5),F(2,3)):
    z=((1-t*t)/(1+t*t),2*t/(1+t*t))
    for h in range(-2,3):
        c=add(one,mul(z,[(1,0),(0,-1),(-1,0),(0,1)][h%4]))
        g=add(z,(-1,0))
        A=((h+1),-2)
        B=(3,h)
        plus=add(scale(mul(c,A),1-t),mul(g,B))
        minus=add(scale(mul(c,A),1+t),scale(mul(g,B),-1))
        assert add(plus,minus)==scale(mul(c,A),2)
        assert add(scale(plus,1+t),scale(minus,t-1))==scale(mul(g,B),2)
a=F(1,12)
c=F(1,6)
assert F(1,3)>c+a and c>a
assert 8*a*a/2/4==F(1,144)
print('15 branch identities and trajectory separation constant passed')
