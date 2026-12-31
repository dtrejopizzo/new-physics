from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
S=231
beta=F('.051')
eps=24*(F(22,7)**2/32)**9+F(22,7)/9000
c=F(2,5)
assert 2*eps*up(3*S)<=beta
eta=F('.8')
N=100000
# variance and bias combined before normalization
bare=(up(S)+1/c)**2*((c+2*eps)/N+(2*eps)**2)/eta**2
print('no pilots upper millionths',-(-bare*10**6//1))
for a in map(F,['0','.05','.1','.2','.4']):
    floor=(2*a-(2*a)**3/6)**2/2
    shared=(up(bare)+up(F(2))*a)**2
    risk=F(2,3)
    for size in (2,8,31,127,528,2195,9129,37980):
        risk=((1-eta*(1-beta))*up(risk)+(1+beta)*up(F(2))*a)**2+2*S*(c+2*eps)/size
    print('angle',a,'floor, shared upper, pilot-only drift upper (millionths)',
          int(floor*10**6),-(-shared*10**6//1),-(-risk*10**6//1))
    if a<=F('.2'): assert max(shared,risk)<F(1,2)
# The known segment uses both nearest-neighbor entries.
for a in map(F,['.4','1','1.4']):
    lower=1-a*a/2+a**4/24-a**6/720
    assert lower>0
    segment=bare/lower**2
    assert segment<F(1,2)
    print('segment',a,'upper millionths',-(-segment*10**6//1))
