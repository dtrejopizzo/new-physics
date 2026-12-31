from fractions import Fraction as F
D=4
pi=F(22,7)
eta=F(99,100)
assert pi**2+((pi+F(1,D))/(1-F(2,9*D)))**2<25
p=eta*F(1,9*D)+(1-eta)/2
n=10000
tail=((1+p)**100/2**6)**(n//100)
s=F(707,1000)*eta**2*F(88,100)
assert s>F(60,100)
x=F(n,2)*F(5,100)**2
total=t=F(1)
for j in range(1,60):
    t*=x/j
    total+=t
print('mean lower millionths',s*10**6//1)
print('null upper billionths',-(-10**9//total))
print('miss upper billionths',-(-(2*tail+1/total)*10**9//1))
assert 2*tail+1/total<F(4,10**6)
