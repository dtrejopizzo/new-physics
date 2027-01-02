from fractions import Fraction as F
p=F(22,7)
u=F('3.139')
B=F('.56')
tau=F('3e-7')
kb=F(1380649,10**29)/F(1602176634,10**28)
thermal=kb*F('.03')
hbar=F(662607015,10**42)*10**12/(2*p*F(1602176634,10**28))
A=F('.03')
P=F('.97')*2*u
assert F('.12')/200/8*10/hbar<u
assert P*P*B*thermal>F('.24')**2*A*A
lneed=P*B/(A*tau)
assert lneed>378000000
assert (F('.24')/tau)**2>=640000000000
assert F('.58')*110000/thermal<158000**2
assert 4*p*F('.14')**2<1 and 4*F('3.14')*F('.29')**2>1
assert F('.14')-F('.01')>F('.4')*(F('.29')+F('.005'))
J=4*u*u/F('.015')
assert F('.0024')*F('.54')*J>1
assert 4*F('.24')**2*F('.54')*F('.4')*J>1
assert 4*F('.24')**2*F('.4')>F('.30')**2
L=168000
t=10/hbar
assert tau*L**2/B<t
assert tau*L**2/B>F('.98')*t
# use the two sides separately
for c in [F(1,8),F(1)]:
    D=6*F('.541')*p*F('.12')**2*c*c/200*t*t/L
    s=1-D/2
    assert s>0
    print('coherence ppm above',s*10**6//1)
    for n in (27500,50000):
        r=(24*64+2*n*64/F(63))/(100000*s*s)
        print('targets',n,'ratio ppm below',r*10**6//1+1)
        assert r<(F('1.06') if c<1 else 6)
print('length mm above',lneed//10**6)
assert P*L/t>27*F('2.4')
assert L/2<200*2**9
D=6*F('.541')*p*F('.12')**2/64/200*t*t/L
base=(24*64+2*27500*64/F(63))/100000
for goal,smax,amp,clock in [(1,F('.758'),F('5.5'),97),(393,F('.039'),11,245)]:
    assert base<goal*smax*smax
    need=2*(1-smax)
    assert D*amp**2<need
    assert D*D*F(clock,10)**3<need**2
    print('goal',goal,'requires amplitude above',amp,'or unamplified deadline ps above',clock)
