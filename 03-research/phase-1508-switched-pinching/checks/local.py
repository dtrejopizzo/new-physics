from fractions import Fraction as F
def bounds(x):
    a=s=F(1)
    for j in range(1,21):
        a*=x/j
        s+=a
    return s,s+a*x/21/(1-x/22)
# exp(.69)<2, exp(20)=exp(1)^20
assert bounds(F(69,100))[1]<2
lo=(1-100000/bounds(F(1))[0]**20)*F(69,100)**2/4
assert lo>F(118,1000)
for x in [F(5,8),F(5,4)]:
    assert x/bounds(x)[1]>F(33,100)
assert F(316)**2<100000
hi=((F(2,316)+F(16,10000))/F(26,100)/F(33,100))**2
assert hi<F(86,10000)
print('log exposure MSE: static > 118/1000, switched < 86/10000')
