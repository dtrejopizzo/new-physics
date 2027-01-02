from fractions import Fraction as F
weights=[64 >> (bin(i).count("1")*(bin(i).count("1")-1)//2) for i in range(16)]
Z=sum(weights)
m=sum(weights[1::2])
p=sum(weights[3::4])
d=sum(weights[::4])
print(Z,m,p,d)
assert (Z,m,p,d)==(545,185,49,224)
assert Z*p<m*m and F(64,Z)>F(1,64)
assert min(F(1,400),F(1,500))/2==F(1,1000)
