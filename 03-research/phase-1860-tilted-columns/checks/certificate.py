from fractions import Fraction as Q

n=10000
h=Q(1+n,2*n*n)
q=Q(49,100)/(Q(49,100)-h)
f=Q(9,4)+2*(h+q*((Q(7,10)*(1+1/q)-1)**2+Q(1,4*n)))
m=Q(351,100)
l=Q(151,200)
u=Q(51,100)
b=Q(119,100)
s=(m-l)*l
lo=Q(1442,1000)
hi=Q(1443,1000)
assert lo**2 < s < hi**2
assert m+Q(149,100)==5 and l+Q(49,200)==1 and u+Q(49,100)==1
y=m-b-s/b
g=(s/b+n*y)/(n*n)
w=u-g
assert y>0 and w>0 and b+w>hi and q>0
f2=m-b+g+(b+w-lo)**2/w+b*y/(w*n)
loss=6-f/2-f2
assert loss>Q(283,125)
print('N',n)
print('first gain upper',f)
print('second gain upper',f2)
print('loss lower',loss)
