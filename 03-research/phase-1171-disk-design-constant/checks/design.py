from fractions import Fraction as F
for j in range(-99,100):
    m=F(j,100)
    for g in (F(1),F(-3,4),F(0)):
        assert g*g/(1+m)==(1-m)*g*g/(1-m*m)
for a in range(1,21):
    for d in range(1,21):
        b=F(1,2)
        assert 1/(a-b*b/d)==d/(a*d-b*b)
print('597 paired identities and 400 nuisance inversions OK')
