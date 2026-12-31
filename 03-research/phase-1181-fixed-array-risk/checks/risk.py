from fractions import Fraction as F
N=100000
k=F(3,4)
c=F(2,5)
R=F(31,100)
m=9
b=k+F(1,4)/(1-c*(1+R))
assert b*R**2<1 and c*(1+R)<1
q=R**2/(m+2)
s=2*q*R**2/(m+3)
gamma=1/(48*(F(5,2)))
lo=(1-b*q/4)**2/(1-c*gamma+b*b*s/(4*k*(1-R))+(4*m*(m+1)/(R**2*(m-1))+6*b+9*b*b*q/4)/(N*k))
g=1-F(2,3*10000)
n=N//2
root=F(223606,1000)
assert root**2<n and n*(1-g)**2<=(1+g)**2
hi=n/(g*g*(1+root)**2)
print('normalized lower floor ppm',int(lo*10**6))
print('normalized upper ceil ppm',int(hi*10**6)+1)
assert lo>hi
