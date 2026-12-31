from fractions import Fraction as F
def q(x): return F(x,1000)
assert q(411)**2<q(169) and q(511)**2>q(261)
assert q(411)*F(23,24)>q(392) and q(511)*q(1017)<q(538)
assert q(465)+F(3,2)*q(73)<q(575)
assert 1-2*q(54)-2*q(575)**2>0
assert 4*(q(900)*q(19))**2>q(1)
assert 8/(q(54)*(1-q(54)))<160
r=F(1,10**23)
t=F(1,200000)
assert q(900)*t-2*r>F(4,10**6)
cost=3/(F(4,10**6)**2)
assert cost<2*10**11
inflation=(1+100*r+3*10**12*r)**2
ratio=(1-10**6*r)**2/inflation
assert ratio>1-F(1,10**10)
print('radius',r,'loss ceiling in trillionths',int((1-ratio)*10**12)+1)
