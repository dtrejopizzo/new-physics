from fractions import Fraction as Q
p,c=Q(7,10),Q(1,2)
a,b,d,e=[Q(i,20) for i in range(1,5)]
def f(x):
    return c*c/(p+x)
m=c*c/(p+2*e)**2
h=2*c*c/(p+2*e)**3
g=min(b-a,d-b)
lower=min(f(b)-f(d),m*a/6,h*g*g/24)
top=(f(a)+f(b))/2
upper=top-f((a+b)/2)
assert top==Q(31,96) and 0<lower<=upper
print('absolute Fisher trace deficit',lower,upper)
print('relative deficit',lower/top,upper/top)
