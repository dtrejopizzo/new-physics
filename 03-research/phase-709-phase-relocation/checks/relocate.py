from fractions import Fraction as F
from math import factorial
eta=F(9,10)
gap=1-eta
D2=eta*144*(88**2+F(144**2,12)+9)/F('6.28')
assert D2<200000
assert sum(F('2.31')**n/factorial(n) for n in range(15))>10
action=24*F('2.31')
assert 4*D2/gap< F('14.2')**6
assert D2/gap<1415**2
lag=F(1,1000)
omega=F('.801')
assert F('.8')*(2*F('.25')/F('.24996')-1)<omega
assert 2*1415+omega*F('14.2')<2842
assert F('14.2')+lag*2842<18
assert action<F('7.5')**2
assert 1415+omega*F('7.5')<1422
cost=action+lag**2*1422**2
assert cost<58
print("action <",action,"peak <",F('14.2')+lag*2842,"command energy <",cost)
assert F(3,2)*F(1,15000)<=F('.0001')
