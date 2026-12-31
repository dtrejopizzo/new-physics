from fractions import Fraction as F
t,u,xi=F('.9025'),F('.81'),F('.98')
r,m=F('.855'),(t+u)/2
assert r*r==t*u
floor=1-(m+xi*(m+2*r))/4
a,b,c=F(1,300),F(1,75),F(1,300)
x,y=b+c,a+b
delta=floor+xi*((r+m)*y+2*r*c)/2
A,B,C=x-x*x,y-y*y,b-x*y
res=(F('.192')/(xi*m))**2-A-B
assert res>0 and 4*(A*B-C*C)>res**2
assert delta<F('.174')<F('.17407')
print('delta =',delta,'and L > 0.192')
# scale r to 1, sample both sides of m/r = 2
for j in range(1,101):
    s=F(j,100)
    for m in (4/s-1-s,):
        h=m-1+2*s
        assert m>=2 and 2*h>s*s
        assert 4+s*s==s*(2+h)<=h*h+s*s
        assert h<=1+m
for j in range(101):
    m=1+F(j,100)
    h=m+1
    assert min(5,h*h+1)>=2+h
print('201 slope allocation controls')
