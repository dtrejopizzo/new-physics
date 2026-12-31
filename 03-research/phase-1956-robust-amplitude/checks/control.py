from fractions import Fraction as Q
x=Q(1,3)
lo=4*sum(x**n/n for n in range(1,40,2))
hi=lo+4*x**41/(41*(1-x*x))
assert hi<min(Q(7,5),1+x+x*x/2+x**3/6)
assert 1+Q(1,100)>1/(1-Q(1,144))
assert Q(1,100)+Q(9,100)*Q(84,25)<Q(313,1000)<Q(45,100)-1/(16*Q(99,100))
m=10**8
l,r=m//2,m
while r-l>1:
    mid=(l+r)//2
    if (2*mid-m)**2*hi<m*m:
        l=mid
    else:
        r=mid
assert (2*l-m)**2*hi<m*m<(2*r-m)**2*lo
print(l,r,"out of",m)
