from fractions import Fraction as F
from itertools import product
from collections import Counter
w,e=F(1,6),F(9,10)
u=1-e
# Fixed selected species on each of two rails. First four base hits required.
# Counts by incident excess over the eight required survivors.
co=Counter()
for i,j in product(range(2),repeat=2):
    for k in ('O','A','B1','B2','C1','C2'):
        ports=[i,i,j,j]
        if k=='A':ports=[x+1 for x in ports]
        if 0 in ports:continue
        mult=1
        for size in ports:mult*=size
        co[sum(ports)-4+(2 if k[0] in 'BC' else 0)]+=mult
assert co=={0:2,2:12,4:16}
D=sum(n*u**k for k,n in co.items())
def sign(r,c):return (-1)**bin(r&c).count('1')
for i,j,k in product(range(2),repeat=3):
    x=[i,i,j,j]
    y=[k+2]*4
    for out in product(range(4),repeat=4):
        a=b=c=1
        for r,h,l in zip(out,x,y):
            a*=sign(r,h)
            b*=sign(r,l)
            c*=sign(r,h^l)
        assert a*b==c
P=16*w**3*e**8*D*4*w*(1-u*u)
r=2*F(99,100)**3/D
p=w*(1+2*u*u+3*u**4)
a=p+w*e**4
b=w*(e**2+e**4)
Q=12*b*b*(2-a-2*b)*e**4*(p+w)/(1+e**2)**2
v=2*F(99,100)**3/(6*p+1)
U=F(34026,10**6)
assert P*r*r>U and 2*P*r*r>Q*v*v and P*r*r<Q*v*v
print("Loss coefficients",sorted(co.items()),"Walsh checks",8*4**4)
for name,x in [('P',P),('visibility',r),('two axes',P*r*r),('aligned',2*P*r*r),('parity two axes at zero',Q*v*v),('aligned contrast',2*P*r*r),('two axes ratio to ceiling',P*r*r/U)]:
    print(name,"floor millionths",int(10**6*x))
from math import comb
# Eight axes mod pi. Exact averages of degree at most 14.
moment=lambda k:F(comb(2*k,k),4**k)
s=sum(r**(2*k)*(moment(k)-moment(k+1)) for k in range(7))
print("eight axes floor millionths",int(10**6*2*P*r*r*s))
