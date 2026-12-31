from fractions import Fraction as F
m=F(36,37)
x=3*m/4-1
y=-x/5
C=m*m+4*(x*x+y*y)+(x+y)**2
assert 8*C==F(384,37) and 2*m+F(3,4)*(8*x+2*(x+y))==0
assert 8*y+2*(x+y)==0
assert 8*C*F(15,4)==F(1440,37)
# conservative design for radius shortfall <= 1/100
l=-F(1,4)+F(1,50)
mu=F(1,50)
X=(1-mu)*(mu-l)
Y=F(1,4)
Z=1-mu**2-X-Y
A=(1/X+1/Y)/2
B=2/Z
risk=F(286,100000)*(2*A+B)/F(49,50)**2
assert X<=Y<=Z and risk<F(37,1000)
print('curvature coefficients',8*C,8*C*F(15,4))
print('score cost, risk upper millionths',-(-(A+B)*10**6//1),-(-risk*10**6//1))
