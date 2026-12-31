from fractions import Fraction as F
n=57*74+37
assert n==4255
tail=58*2*F(4,40)**16*(1+F(40,15))
assert tail<F(2,10**12)
a=F(988,1000)*F(32,100000)
err=F(1,10**9)
assert F(99,100)*(F(14,1000)-F(1,20000))**2-tail-err>F(3,5)*a
c=F(22,14)*F(232*10**6,5*10**14)
loss=F(424,10**6)**2+c*c+F(31,10**8)+F(8,10**9)+tail+err
assert loss<F(5,10**7)
assert 868*10**9*F(4,10**21)<F(4,10**9)
assert F(90,10**6)**2>F(8,10**9)
assert F(15,10**7)**2>F(2,10**12)
assert n*F(23,10**14)<err
print('rail modes per shot without reuse',2*n)
print('clean ceiling ppt',int(loss*10**12)+1)
