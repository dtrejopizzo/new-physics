from fractions import Fraction as F
def atan(x,n):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
lo=16*atan(F(1,5),12)-4*atan(F(1,239),13)
hi=16*atan(F(1,5),13)-4*atan(F(1,239),12)
n=100000
p=F(4,5)
a=1/(n*p+1)
b=1/((n+1)*p)+6/((n+1)*(n+2)*p*p)
def risk(d):
    x=lo/(d+1)
    y=hi/(d+1)
    return a+(1-a/2)*(x*x-x**4/12), b+(1-b/2)*y*y
for d in (1389,1390,1391,1392):
    l,u=risk(d)
    print(d,int(l*10**12),int(u*10**12)+1)
target=F(176,10**7)
assert risk(1390)[0]>target>risk(1391)[1]
