from fractions import Fraction as F
h=F(1,2)
count=0
for i in range(1,65):
    a=F(i,8)
    for j in range(1,i+1):
        b=F(j,8)
        if a*b<h*h:continue
        if b<=h:
            s,t,l=1,0,2*b
        else:
            s,t,l=2*b*(2*a-1)/(4*a*b-1),2*a*(2*b-1)/(4*a*b-1),1
        assert 2*a*(s-1)+l*t==2*b*(t-1)+l*s==0
        assert a*(1-s)**2+b*(1-t)**2+s*t==a*(1-s)+b*(1-t)
        count+=1
print('unequal variance grid',count)
count=0
for i in range(4,65):
    v=F(i,8)
    for j in range(i):
        c=F(j,8)
        if v*v-c*c<h*h:continue
        if v-c<=h:
            a=b=h
            l=2*(v-c)
        else:
            D=4*(v*v-c*c)-1
            a,b,l=1-(2*v-1)/D,2*c/D,1
        assert a>=b>=0 and 0<=l<=1
        assert 2*v*(a-1)+2*c*b+l*a==2*v*b-2*c*(1-a)-l*b==0
        loss=2*v*((1-a)**2+b*b)-4*c*(1-a)*b+abs(a*a-b*b)
        assert loss==(v-c if v-c<=h else a)
        assert (loss<h)==(v-c<h)
        count+=1
print('two-coordinate grid',count)
# Mean occupation one. Bound the flag error by truncating after 16.
from math import isqrt
lower=upper=F(0)
for n in range(17):
    z=isqrt(n*(n+1)*10**24)
    lower+=(n+h-F(z+1,10**12))/2**(n+1)
    upper+=(n+h-F(z,10**12))/2**(n+1)
upper+=h/2**17
print('flag loss x1e6 floor ceil',int(lower*10**6),-int(-upper*10**6//1))
