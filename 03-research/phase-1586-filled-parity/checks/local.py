from fractions import Fraction as F
def f(s): return F(str(s))
q=f(.81)
a,b=f(.935),f(.031)
assert a*a<=4*q*q/3 and b*b>=F(960,10**6)
m,n=21600,100000
d=a*a*(a-b)**2/(f(1.5)*((a-b)**2+F(4800,m)))
assert d>f(.458)
s=f(.111)
k=q*q/120
assert F(m,n)*k+F(n-m,n)*f(.458)/32>s*s
for p,c in [(.2975,4.8),(.5,4.8),(.19625,6.4),(.60125,6.4)]:
 assert f(p)*(1-f(p))*f(c)>1
kl=2*(s-f(.004))**2/(f(2.6)*k)
fi=4*s*s*f(.2975)*f(.7025)/k
assert kl>f(1.61) and fi>f(1.88)
assert f(.9)/(f(.98)*f(.99))<f(.928)
assert f(.98)-f(.9)/f(.99)>f(.07)
assert f(.268)**2<f(.072) and 4/f(.268)+1/(2*f(.268)**3)<50
print('direction',d,'KL ratio',kl,'Fisher ratio',fi)
