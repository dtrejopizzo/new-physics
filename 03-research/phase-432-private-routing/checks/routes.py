from fractions import Fraction as F
from itertools import combinations, permutations
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
ports=range(7)
pairs=list(combinations(ports,2))
def dist(i,j):return min(abs(i-j),7-abs(i-j))
def kept(p):
    return sum({dist(i,j),dist(p[i],p[j])}=={1,3} for i,j in pairs)
swap=(5,1,6,3,4,0,2)
assert kept(swap)==max(map(kept,permutations(ports)))==8
for i,j in pairs:
    assert sorted(dist(i*k%7,j*k%7) for k in (1,2,4))==[1,2,3]
def layer(i,shift):
    if i==0:return 0
    base=1 if i in (1,2,4) else 3
    k=next(j for j in range(3) if base*2**j%7==i)
    return base*2**((shift-k)%3)%7
for shift in range(3):
    for i in ports:
        assert layer(layer(i,shift),shift)==i
        assert layer(layer(i,0),shift)==i*2**shift%7
print('5040 pair designs, 21 edge orbits and 3 switch settings passed')
A=F(853,1000)*F(623,1000)
B=F(854,1000)*F(901,1000)
D=A+F(853,1000)*F(900,1000)
L=(2+B-A)**2/D
delay=F(1,10000)
for layers,n,mass in [(1,700,F(16,49)),(2,1300,F(4,7))]:
    for R in (96,128,192,256,512,1024):
        h=R-1-delay
        p=F(314,100)
        lost=2*(1/h+5/(p*F(4,9)*h*h))/(F(4,9)*p*p)
        err=5*F(22,7)*delay+F(1,1000)+2*layers*F(1,10000)
        z=mass*F(16,25)-err-lost
        mu=4166*z
        if mu<n or (mu-n)**2/(2*mu)<=12: continue
        risk=(up(F(12))*(L*(err+lost)/z+F(1,2*n))+up(12*F(2,100)**2+8*L**2/(4*n)))**2+24/F(27,10)**12
        print(layers,R,n,z*10**6//1,-(-risk*10**6//1))
        if layers==2 and R>=256: assert risk<F(1,8)
        if layers==2:
            switch=F(4,10000)
            pre=lost+err-switch
            delta=F(2,100)+L*pre/(mass-pre)
            full=(up(F(12))*(L*switch/z+F(1,2*n))+up(12*delta**2+8*L**2/(4*n)))**2+24/F(27,10)**12
            assert full<F(1,8)
            print('affine',R,-(-full*10**6//1))
for i,j in pairs:
    assert {tuple(sorted(((m*i+b)%7,(m*j+b)%7))) for m in (1,2,4) for b in ports}==set(pairs)
