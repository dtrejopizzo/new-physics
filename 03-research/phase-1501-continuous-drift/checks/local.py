from fractions import Fraction as F
t=F(2,5)
l=F('.398')
assert t*t*F('.992')>l*l and F('.633')**2>t
m=5000
n=100000-m
h=F('.005')
s=F('.05')
assert F('.02367')**2>=F('2.8')/m
v=(F('.02367')+2*F('.633')*h)**2
assert v<=F('.0009')
Q=F('.7')*(t/(1-s)+v/s)-l*l*(1-h*h/2)**2
V=Q/n+1/(2*s*s*n*(n-1))+(t*h*h/2)**2
assert 25*100000*V<4
print('scaled finite upper',25*100000*V)
assert (1-t)**2/2==F('.18')
for x in [t,l]:
    assert F(1,5)**2*4/(1-t*t)==F(4,21)
    assert (1-x*x)/2-x*(1-x)==(1-x)**2/2
print('critical covariance identities passed')
assert 1+2*t+(1-l*l)/2-2*l*(1-t)<2
assert F(21,4)-F('.0162')*2*l*l/t**4<F('5.06')
print('synchronized strict bound passed')
