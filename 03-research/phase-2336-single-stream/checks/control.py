from fractions import Fraction as F
for d in range(7):
    q=F(2**d,64)
    assert (5*q/24+F(7,96))**2>=q/16
assert F(1,16)<=F(7,96)<F(1,8)-F(1,20)
assert F(3,8)*(F(7,10)*(1-F(22,112)**2/2)-F(5,24))>F(1,8)+F(1,20)
risk=F(4,196)+F(224,40000)/F(3,8)/F(4,5)**2
assert risk<F(44,1000)
print("7 local radii; score gaps > 1/20; risk bound", risk)
