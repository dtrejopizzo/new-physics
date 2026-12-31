"""Exact mesh transfer at D=4. No optimization over the grid is claimed."""
from fractions import Fraction as F
A,S,P,D=map(F,('.018','.16','.09','4'))
assert F(2,5)**2*2*F('3.14')>1
assert 8*F('.36')**2>1
for m in [160,320,640]:
    h=D/m
    delta=S*h
    levels=2*P/delta
    assert levels.denominator==1
    smooth=F(2,5)*6*F(5,8)*S*h*h*2
    quant=F('.36')*D*delta**2/4
    err=A*(smooth+quant)
    assert F('.011617100')-err>F('.01161')
    print(m,int(levels)+1,'levels, error upper in trillionths',1+int(err*10**12),
          'grid reward lower in trillionths',int((F('.011617100')-err)*10**12))
