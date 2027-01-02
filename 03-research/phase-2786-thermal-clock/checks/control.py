from fractions import Fraction as F
# 6.62607015e-34 / 1.380649e-23 times 1e12
h_over_k=F(662607015,1380649)/10
T=h_over_k/100/F(221,1000)
assert T<F(218,100)
assert h_over_k/100/32000<F(15,10**6)
assert 200000/F(92,10)>21739 and 40*800==32000
pi=F(22,7)
m=F(127,1000)
assert 2*pi*F(92,10000)*T*F(1001,1000)<m
assert F(11134,100000)+4*(12*F(1001,1000)/10000+F(576,10**6))/100<F(112,1000)
assert sum(F(5)**j/d for j,d in enumerate([1,1,2,6,24,120,720]))>100
tv=2*m*m*F(112,1000)*(1+4*m*m)
J=tv/F(22,100)
risk=1/(16000*J+(pi/F(35,100))**2)
print('T fs upper',int(T*1000)+1,'TV ppm upper',int(tv*10**6)+1,'risk millionths lower',int(risk*10**6))
assert risk>F(27,10000)
