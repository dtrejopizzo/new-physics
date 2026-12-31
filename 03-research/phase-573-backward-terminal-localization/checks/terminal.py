from fractions import Fraction as F
K=10**25
R=10**40
T=10**16
assert F(4*33,K)<F(4,10**12)**2
assert F(2*K,32)<10**24
assert 2+10**24+F(1,K)+10**12*(T+10**13)<2*10**28
amp=116*2*F(22,7)*F(6,10**12)
assert 2*amp<F(9,10**9)
assert F(489+9,10**9)<F(5,10**7)
assert F(99,100)*(F(14,1000)-F(1,20000))**2-F(9,10**9)>F(3,5)*F(988,1000)*F(32,100000)
print('amplitude upper trillionths',int(amp*10**12)+1)
print('event upper ppb',int(2*amp*10**9)+1)
assert F(372,10**6)**2+F(9,10**9)<F(384,10**6)**2
assert F(434,10**6)**2+F(31,10**8)<F(5,10**7)
assert F(14,1000)**2-F(9,10**9)>F(13999,10**6)**2
assert F(99,100)*F(13949,10**6)**2>F(3,5)*F(988,1000)*F(32,100000)
print('clean ceiling ppb',499,'alarm floor preserved')
