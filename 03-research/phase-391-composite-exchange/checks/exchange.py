from fractions import Fraction as F
from math import comb
g=1414*16*9
bad=8*comb(9,5)*(1414*F('1e-5'))**5
risk=F('.000656585')+F('.49')*(bad+4*g*F('.04')**9)
print('raw',36*g,'risk upper trillionths',-(-risk*10**12//1))
assert risk<F('.000657')
