from fractions import Fraction as F
from itertools import product
b,t,h=map(F,(".1",".95",".012"))
N=100000
def info(tag):
    table={}
    for a,c,i,j in product(range(2),repeat=4):
        key=(a*i,c*j,tag(i,j))
        w=h**(i+j)*(1-h)**(2-i-j)/4
        p,s=table.get(key,(0,0))
        table[key]=p+w,s+w*(-1)**(a+c)
    return sum(s*s/p for p,s in table.values())
k0=info(lambda i,j:0)
k1=info(lambda i,j:i*j)
assert k0==h*h/(2-h)**2 and k1==h*h==info(lambda i,j:(i,j))
def K(p): return k0+p*(k1-k0)
D=N*t*t*b*b*K(F(".03"))
J=D/(1-b)
r,x=F(".047"),F(".2")
assert r*r>=25*J*J/18 and x*x>=J
lower=b*b*(1-D*(1+r+r*r/3+(2*x/3+3*r/2)/9)/4)
def upper(p): return b*b/(1+N*b*b*t**4*K(p)/4)
U=F(38682766156201,3906250000000000)
print(lower,U,upper(F(".12")),upper(1))
assert lower>F(".009904")>U>F(".009901")>upper(F(".12"))
assert upper(1)<F(".009716")
