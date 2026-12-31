from fractions import Fraction as F
g=F(1,100)
err=20+4
assert (1+g)*38+err<64<(1-g)*90-err
assert 78+10<89 and 89+10<100
Alo=F(314159,100000)*2**37
Ahi=F(22,7)*2**37
assert 431*10**9<Alo<Ahi<433*10**9
assert 2*Alo*F(99,100)>850*10**9
assert Ahi*F(1,10**20)<F(5,10**9)
assert F(136*2,3)>90
assert F(314159,100000)/(2*F(20,10**9))>78500000
assert F(22,7)/(2*F(20,10**9))<78600000
assert F(136,10**9)*11500000<F(314159,200000)
assert F(4,10**9)/Alo<F(93,10**22)
print('fine pointer rms generator between 78500000 and 78600000')
print('threshold bits for spectral cohort',58*40000)
