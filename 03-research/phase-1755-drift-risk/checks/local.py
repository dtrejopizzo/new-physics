from fractions import Fraction as F
p=F(99999,100000)
s,t=F(1249,10000),F(1251,10000)
R=F(1,10)
A,B=F(992,1000),F(486,100)
M=775
D=64*A*A+B*B
assert p*p*(1-t*t)>A*A
assert (1-t*t)**63>F(608,1000)**2
assert (1-s*s*(1-R*R))**63<F(62,100)**2
H=(63*t/A)**2/6
g=p**64*(64*A*A+B*64*p*F(999,1000)*s*F(608,1000))
h=B*64*t*H*F(608,1000)
assert 64*A+B*64*t*F(62,100)<D*F(103,100)
for k in [20,50,100,200,400,800]:
    w=R*R/(2*(k+2))
    J=2*k*(k+1)/((k-1)*R*R)
    Z=M*D+1/w
    d=Z-M*g
    assert Z>M*D*F(103,100)
    m4=3*w*R*R/(2*(k+3))
    m6=5*m4*R*R/(2*(k+4))
    U=2*(M*D+d*d*w+2*d*M*h*m4+(M*h)**2*m6)/Z**2
    L=4/(100000*F(4,3)*(1+3*R*R/((k+2)*(1-R*R)**2))+2*J)
    print(k,'upper ceil, lower floor x 1e9',-int(-U*10**9//1),int(L*10**9))
    if k==100:
        assert U<F(152,100)**2/100000
        E=2*M*(64*A+B)*F(1,1000000)/Z
        W=U+2*F(48,10000)*E+E**2
        assert U<F(48,10000)**2
        single=4/(100000*(1+3*R*R/((k+2)*(1-R*R)**2))+2*J)
        assert W<L and W<single*F(83,100)
        print('offset upper ceil, single lower floor x 1e9',-int(-W*10**9//1),int(single*10**9))
