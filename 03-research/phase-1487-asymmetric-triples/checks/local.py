from fractions import Fraction as F
# Positive intensities and tangent for the failed matched triple test
p=[1,F(1,100),F(1,100),1]
v=[0,1,-1,0]
def info(row):return F(sum(x*y for x,y in zip(row,v))**2,sum(x*y for x,y in zip(row,p)))
from itertools import combinations
A=[[3+8*(i==j) for i in range(4)] for j in range(3)]
B=[[(7 if j<3 else 3)*int(k in (i,j)) for k in range(4)] for i,j in combinations(range(4),2)]
assert list(map(sum,zip(*A)))==list(map(sum,zip(*B)))
a=sum(map(info,A))/60
b=sum(map(info,B))/60
assert a>b
print('matched comparison fails',a,b)
q=F(87,199)
u,w=F(11,20),F(3,20)
L=u/w
t=u-3*w
alpha=t*q/u
r=1/(1-alpha)
D=(u+w)/t-L*r
loss=1/(1/D+L*alpha)
assert D>0 and loss>r
print('excess coefficient',r,'compensating deficit',loss)
print('minimum sacrifice per unit gain',loss/r)

assert loss/r>F(147,100)
