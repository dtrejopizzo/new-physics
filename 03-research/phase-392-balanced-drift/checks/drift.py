from fractions import Fraction as F
from math import comb
G=1414*144
bad=8*comb(9,5)*(1414*F('1e-5'))**5
for m,a,s in [(9,F('.08'),F('2e-8')),(3,F('.01'),F('8e-8'))]:
    x=[F(2*j+1-4*m,2) for j in range(4*m)]
    one=x[m:3*m]
    zero=x[:m]+x[3*m:]
    assert sum(one)==sum(zero)==0
    assert sum(map(abs,one))==m*m
    assert sum(v-u for u,v in zip(zero[::2],zero[1::2]))==3*m
    e=max(4*(a/2)**m+s*m*m/2,3*m*s/2)
    risk=F('.000656585')+F('.49')*(bad+G*e**2)
    print(m,'error',e,'phases per copy',144*4*m,'total',G*4*m,'risk ceiling trillionths',-(-risk*10**12//1))
    assert risk<F('.000657')
