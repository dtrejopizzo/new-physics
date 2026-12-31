from fractions import Fraction as F
d=16
g=F(16,15)
pi=F(22,7)
def sinc_lower(t):
    x=(pi*t)**2
    return 1-x/6+x*x/120-x**3/5040
# sinc decreases on [0,pi]. Use monotonicity of the polynomial
# in squared argument instead to allow 22/7 > pi.
assert F(1,60)**2 < 4*F(1,6)*F(3,5040)
L=15
R=64
second=F(64)+5/(9*g)+F(1,100)
tail=second/R**2
for label,frac,rails,cut in [('exact',F(1),False,False),('clock',F(9,10),False,True),('interaction',F(1),True,True)]:
    lower=frac/d
    for k in range(1,d):
        r=F(k,d)
        lag=1-(pi*r/5)**2/2 if cut else F(1)
        width=max(F(0),1-F(k,L)) if rails else F(1)
        lower+=frac*F(2*(d-k),d*d)*max(0,sinc_lower(frac*r))*(1-r)/g*lag*width
    if cut:
        lower=F(16,25)*(lower-tail)+F(9,25*d)
    print(label,int(lower*10**6),int((lower-F(2,d))*10**6))
