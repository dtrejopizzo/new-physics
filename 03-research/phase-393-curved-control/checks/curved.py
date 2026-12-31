from fractions import Fraction as F
from math import comb
G=1414*144
bad=8*comb(9,5)*(1414*F('1e-5'))**5
for m,a,s in [(9,F('.08'),F('9e-9')),(3,F('.01'),F('3e-8'))]:
    assert sum(abs(2*j+1-2*m) for j in range(2*m))==2*m*m
    e=max(4*(a/2)**m+s*m*m,m*s)
    h=m*s
    risk=F('.000656585')+F('.49')*(bad+G*(e+h)**2)
    print('depth parameter',m,'rotation',e,'scalar',h,'risk ceiling trillionths',-(-risk*10**12//1))
    assert risk<F('.000657')
