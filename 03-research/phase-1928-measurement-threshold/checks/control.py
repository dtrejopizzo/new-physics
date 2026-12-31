from fractions import Fraction as Q
moment=Q(4**2,24)-Q(4**4,1920)
assert moment==Q(8,15)
# 3 < pi < 22/7
lower=12*moment**2/(16*Q(22,7))
upper=Q(1,6)+Q(3,12)
slope=Q(1,2)-Q(15293,10**6)
assert Q(1,15)<lower<upper<slope
print('critical slope between',lower,upper)
print('critical energy-time product between',Q(1,100),15)
