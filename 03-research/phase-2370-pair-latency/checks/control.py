from fractions import Fraction as F
def moment(k):
    return F(1,k+3)-F(2,k+4)+F(1,k+5)
assert moment(0)==F(1,30)
assert moment(1)==moment(0)/2
assert moment(2)/moment(0)-F(1,4)==F(1,28)
assert 1-28*F(1,4)**2==-F(3,4)
cross=30*F(3,4)**3/3/8
assert cross==F(135,256)
print("error coefficient",cross/4)
