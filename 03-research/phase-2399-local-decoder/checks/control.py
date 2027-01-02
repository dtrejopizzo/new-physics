from fractions import Fraction as F
pi=F(22,7)
assert 20+4*pi**2+pi*F(3,4)+5*pi*F(3,8)<70
L=12*(F(3,8)*70+F(3,16))/700000
error=8*pi*20*L**2
assert L<F('.00046') and error<F('.00011')
assert error+64*F('.000005')+16*F('.00001')<F('.00064')
for a in (0,1):
    r=1-a
    assert (r^a)==1
    for label in (0,1):
        assert (label,(r^a^1)^label)==(label,label)
for shift in (2,12):
    assert -7+shift>=-5 and 11+shift<=23
print('leakage norm upper',L,'cold score error upper',error)
print('total below .00064, extra time 10, interaction range at most 36')
