from fractions import Fraction as F
for i in range(1,50):
 s=F(i,100)
 h=3*s+F(3,2)
 beta=2*s/h
 assert beta==F(4,3)*s/(2*s+1)
 assert 1-1/beta==-F(1,2)-F(3,4)/s
for k in range(1,61):
 m=2**k
 assert 2*(2*m)*(2*m-1)//2<4*m*m
 N=m+1
 assert 87*(N//(200*(k+2)))*(k+2)<=N//2
for i in range(101):
 t=F(i,100)
 a,b=(1-t*t)/(1+t*t),2*t/(1+t*t)
 assert 4*a*a+4*b*b==4
print('49 exponents, 60 shell budgets, 101 mixed-slot traces')
