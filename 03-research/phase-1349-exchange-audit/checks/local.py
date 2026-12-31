from fractions import Fraction as F
C=F(9,8)
assert 9*(F(1,9)+F(3,32)**2)<C
p=F(1,8)
rho=(1-p)*C/(p+(1-p)*C)
assert rho**46<F(1,200)
D=86000
t=F(82,10000)
exponent=D*t*t/(2*(F(4,9)+2*t/3))
def exp_lower(x):
    term=total=F(1)
    for i in range(1,19):
        term*=x/i
        total+=term
    return total
assert exp_lower(exponent)>400
assert exp_lower(F(4,9)*p*84)>100
bound=t/2+F(45,D)
assert bound<F(47,10000)
print('miss factor',rho,'Bernstein exponent',exponent,'absolute x error',bound)
print('phase defect mean',F(84,100000))
