from fractions import Fraction as F
from math import comb
for x in range(256):
    g=x^(x<<1 & 255)
    b=0
    a=-256+255
    for j in range(8):
        b^=(g>>j)&1
        assert b==((x>>j)&1)
        a-=(1-2*b)*(1<<j)
    assert a==2*(x-128)
N=1414
for d,angle in [(9,F('2e-6')),(11,F('3.5e-6'))]:
    k=(d+1)//2
    gates=N*16*d
    bad=8*comb(d,k)*(N*F('1e-5'))**k
    risk=F(656585,10**9)+F('.49')*(bad+gates*angle**2/4)
    print('wires',8*d,'phases',gates,'risk ceiling in trillionths',-(-risk*10**12//1))
    assert risk<F('.000657')
