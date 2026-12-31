from fractions import Fraction as Q
from math import isqrt
n=2048
m=n//16
width=16
cap2=Q(n*(width+1),2*width)**2/((n-m+width)*(m-width+1))
terms=[]
for i in range(1,n+1):
    y=Q(n+i,256*n)
    c2=1/(4*y*(1-y))
    terms.append((int(c2*10**10),int(c2*c2*(4*c2-4)*10**10)+1))
scale=10**10
s=sum(a for a,b in terms)
v=Q(scale*sum(b for a,b in terms),s*s)
low=Q(isqrt(s//n),10**5)*(1-v/2)
assert v<1
print("cap upper thousandths",isqrt(int(cap2*10**6))+1)
print("free lower thousandths",int(low*1000))
assert cap2<Q(12,5)**2 and low>6
