"""Rational units and perturbation margins. SI values from thermal.py."""
from fractions import Fraction as F
h=F('6.62607015e-34')
kb=F('1.380649e-23')
f=3*10**9
assert F('0.00599')<h*f/(24*kb)<F('0.006')
# 3.14 < pi < 22/7
assert 54<F(1024*10**9,2*f)/F(22,7)<F(1024*10**9,2*f)/F('3.14')<55
# sufficient e^-GammaT >= 1-GammaT
assert F(1357,1000)<25*F(1024,2*f)*10**6/F(22,7)<25*F(1024,2*f)*10**6/F('3.14')<F(136,100)
assert 14600<F(5,1000)*f/1024<14700
K=F(9,4)
assert F(4,5)/(F(96,100)-F(4,5))<K*K
assert F(3,8)<F(62,100)**2
assert K*(5+F(1,256)+F(1,51200))+F(62,100)*K**3<19
assert F(636,1000)-8*F(5,1000)/(1-F(1,10**10))>F(595,1000)
assert (F(291,10000)/F(595,1000))**2+F(9,100)*F(1,10**5)**3<F(49,1000)**2
print('at 3 GHz: 54-55 ns; temperature ceiling 5.99-6 mK')
print('sufficient lifetime 1.36 microseconds; average exchange ceiling 14.6-14.7 kHz')
print('peak < 2.25, slew < 19, RMS < 0.049')
