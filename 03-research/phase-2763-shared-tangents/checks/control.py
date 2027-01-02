from fractions import Fraction as F
a,b=F(1,4),F(1,2)
v=((1-a)**4+(1-b)**4)/2
cov=(a*a+b*b)/2-((a+b)/2)**2
assert v>=F(1,16) and cov==F(1,64)
h=F(3,20)
u,w,z,t=[(1,x,y) for x in (-h,h) for y in (-h,h)]
assert tuple(-i+j+k for i,j,k in zip(u,w,z))==t
for x in (-h,0,h):
    d=1+x*a
    assert (1-x/d*a)/d==1/d**2
print('vacancy',v,'covariance',cov,'corner and quotient checks passed')
