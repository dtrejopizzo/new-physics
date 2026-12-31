from fractions import Fraction as F
m,n=43200,100000
assert m==1080*40 and (n-m)%4==0
a,b,v=F(923,1000),F(62,1000),F(19200,m)
assert a*a<4*F(4,5)**2/3 and b*b>=F(3840,10**6)
assert F(1155,1000)*b<v
d=a*a*(a-b)**2*2/(3*((a-b)**2+v))
assert d>F(355,1000)
s=F(463,10000)
k=F(4,5)**2/480
assert F(m,n)*k+F(n-m,n)*F(355,128000)>s*s
lo=2*n*(s/2-F(2,1000))**2
hi=F(25,12)*n*k/4
fi=4*s*s*F(2475,10000)/k
assert lo>89 and hi<70 and lo/hi>F(128,100) and fi>F(159,100)
x=[5,1,0,-1,-2,-3]
t=sum(max(i,0) for i in x)
y=[F(0)]*6
for i,u in enumerate(x):
 for j,w in enumerate(x):
    if u>0>w:
        y[i]+=F(-u*w,t)
        y[j]-=F(-u*w,t)
assert y==x and 2*t*t<=3*sum(i*i for i in x)
print('direction',d,'KL bounds',lo,hi,'ratios',lo/hi,fi)
