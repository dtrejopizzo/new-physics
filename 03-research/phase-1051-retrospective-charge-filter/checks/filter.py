from fractions import Fraction as F
N=100000
d=F(4,5)
c=F(4,5)
p=1-d*d*(1-c)/2
k=N*p
assert k==93600
J=d*(1-d)*F(3,4)+d*d*(c+F(1,2))/(1+c)
assert N*p*(1-p)<78**2
stored=(k-39)*J/p
fresh=N*F(2,7)+k*(F(3,5)-F(2,7))
h=F(2,10**10)
err=N**4*h*h*(F(1,5)+F(1,6))+(6*N/h+N*N)*F(1,10**15)
assert stored-err>58180 and fresh+err<58000
print('p k J',p,k,J)
print('stored lower, fresh upper, transfer each',stored,fresh,err)
assert 180*h**4/9==F(32,10**39)
print('strict MSE gap above',180*h**4/9)
from math import factorial
assert sum(F(200**j,factorial(j)) for j in range(201))>10**80
gauss=N**4*h*h*F(3,2)+F(4*N,1)/(h*10**80)+F(2*N*N,10**78)
from math import comb
tail=sum(comb(32,j)**2*F(j-16,100)**64 for j in range(33))/comb(64,32)
assert 2*N*(tail+F(1,2**504))<F(1,10**60)
transfer=40**2*F(1,10**30)/h**2
assert stored-gauss-transfer>58180
assert fresh+F(80,10**80)/h**2+transfer<58000
print('Gaussian strict MSE gap above',180*h**4)
