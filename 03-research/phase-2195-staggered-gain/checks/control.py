from fractions import Fraction as F
N=100000
h=F(1,20000)
l=F(1,40)
r=F(99,100)
e=F(95,100)
# Duplicate the early pulse in the finite design.
a=r**2*(1-(1-r*e)**2)*r*e*F(47,100)*(1-h)/(1+2*l)
Q=10**18
def powbound(base,n,up):
    x=Q
    for _ in range(n):
        x=(x*base.numerator+(base.denominator-1 if up else 0))//base.denominator
    return F(x,Q)
tv=F(11,5000000000)
power=1-powbound(1-a*h,2*N,True)-tv
print('switch power floor millionths',int(power*10**6))
assert power>F(95,100)
print('three decisions union floor millionths',int((power+F(957849,10**6)-1)*10**6))
# pi < 22/7, total common gain excursion .06
pi=F(22,7)
x=pi*F(6,100)/2
assert 1-x*x>r and pi*x<F(3,10)
assert (1+x)/2<F(55,100)
assert F(3,1)*r/16/F(55,100)**2>F(6,10)
assert r*r>F(98,100) and F(47,100)*r*r>F(46,100)
assert (1+F(56,100))/F(98,100)/F(6,10)<3
assert (2+F(3,10)*3)/r<3
assert 2/F(98,100)<3
L=F(1,500)
assert (1+L)/(F(46,100)*r)+L*F(3,10)*3/r<3
assert 3/(1-2*L)<4
edge=2*l*L
rem=2*l+2*(2+1+4)*edge
assert rem<F(52,1000)
assert 1/(F(1,4)-rem)<6
print('inverse ceiling',6,'edge Lipschitz',rem)
