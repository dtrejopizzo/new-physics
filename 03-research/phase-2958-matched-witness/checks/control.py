from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**k/factorial(k) for k in range(80))
q,d,k,p,eta,a,e,t=map(F,['.24','.96','.98','.99','.97','.17','.08','.024'])
V=eta**2*(p*p+(1-p)**2)
g=(1+d*k)/2
assert (1-3*q)**2+3*q*q < (1-2*q)**2
assert F('1.415')**2>2 and F('.707')**2<F(1,2)
assert F('1.415')*e+(1-d*k)/2 < g*V*(a-a**3/6)
c=(1-a*a/2)*F(12,13)-a*F(5,13)
s=F(5,13)+a*F(12,13)
assert c>s*s
fair=(1-a*a/2)*F(12,13)
weighted=V*k*F('.707')*(4*q*fair+(1-4*q)*(c-s*s))
gap=d*(weighted-(1-2*q))
assert gap>t
size=tail(18000*t*t/2)
train=16*tail(4000*e*e/2)
miss=train+tail(18000*(gap-t)**2/2)
assert size<F('.01') and miss<F('.01')
print('conditional lower ppm',int(weighted*10**6),'gap floor ppm',int(gap*10**6))
print('size training miss upper ppm',*[int(x*10**6)+1 for x in (size,train,miss)])
