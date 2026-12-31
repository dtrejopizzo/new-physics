from fractions import Fraction as F
d=F('.0002')
b=F('.00299209')
p=F('.005')
pmax=F('.010001')*(1+F(1,10**9))/2
pmin=F('.009999')/2
assert max(pmax/p-1,1-pmin/p)<F('.000101')
def norm(n, bound):
    assert bound**2>=F(1,4*n)
    return bound
pilot=norm(1000,F('.01582'))
axis=norm(49000,F('.00226'))
error=2*pilot+axis+2*F(1,10**11)+F('.000101')
# sum both coordinates
variance=(d+F('.955')*(b+pmax/2))/(49000*(F('.90')*p)**2)
bias=F('.35')**2*error**2/F('.90')**2
lower=F(45937500,5275980049)
print('variance',variance,'mean cost',bias,'ratio',(variance+bias)/lower)
assert variance+bias<F('.0057') and (variance+bias)/lower<F('.66')
