from fractions import Fraction as F
pi=F(22,7)
c=list(map(F,['.1','.2','.3','1.4']))
assert sum(x*x for x in c)/4==F('.525')
def chi(b,j):
    return (-1)**bin(b&j).count('1')
for h in range(4):
    assert abs(sum(chi(3,j)*c[j^h] for j in range(4)))==1
    for k in range(4):
        assert sum(chi(h,j)*chi(k,j) for j in range(4))==4*(h==k)
dec=3*pi*F(3,8)+2*pi*F('1.4')*(F(3,8)+F(2,256))
assert 20+4*pi*pi+pi*F(3,4)+dec<70 and 70+dec<78
L=F('.00046')
assert L+10*(F(3,8)*78+F(3,16))/700000<F('.00089')
assert F(18,256)**2<F('.005')
e=96*pi*L*F('.00089')+32*pi*pi*F('.525')*(F('.005')**2+2*L*L)+64*F('.000005')
assert e<F('.0048')<F('.0064')
print('score upper',e,'mean squared strength',sum(x*x for x in c)/4)
