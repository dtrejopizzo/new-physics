from fractions import Fraction as F
from math import factorial
N=100000
a=F(28,10**14)
w=F(37,100)
g=w*w+(1-w)**2
r=42001
age=(r*(r-1)+g*(N-r)*(N-r+1))/(2*N)
for q in range(70,3721):
    mu=695+w*(q-1895)
    m=int(mu)
    assert 0<=m-13 and m+14<=1390 and q-(m+14)>=0 and q-(m-13)<=2400
    assert all((mu-m+i)*(m+1+i-mu)<49<(mu-m+i+7)*(m+8+i-mu) for i in range(7))
assert 7*199>=1391
x=F(2825,100000)**2/2
assert 2260*F(2825,100000)-N*F(4,5)*x/(1-x)>31
tail=8*317/sum(F(31)**j/factorial(j) for j in range(90))
third=F(73,10**20)
assert third**2>3*(2*a)**3
cost=N*F(2*28**3,6)*third
upper=F(17594339,10**12)+a*age+tail+cost
print('All sectors checked. Risk ceiling in trillionths',int(upper*10**12)+1,'recovery allowance',cost)
assert upper<F(176,10**7)
