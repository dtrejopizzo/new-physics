from fractions import Fraction as F
v=F(1,1000)
for a,b in [(F(3,5),F(4,5)),(0,-1),(-1,0)]:
    assert (2*v*a/2,2*v*b/2)==(v*a,v*b)
for l in range(4,18,2):
    for M in range(l//2,1000):
        m=2*M//l
        assert m*l>=M and m*l<=2*M
c=1-F('.08')**2/2
risk=16/(25000*c*c)
I=16*100000*v*v/3
assert I<F('.731')**2 and 1/(1+F('.731'))**2>F('.33')
assert risk<F('.00065')
print("encoded risk upper",risk,"independent information upper",I)
