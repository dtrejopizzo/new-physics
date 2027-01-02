from fractions import Fraction as Q
pi=Q(22,7)
def test(h,w,eps,tau,C,margin,L,sine):
    theta=pi+eps
    J=4*theta**2/h
    assert C>w*J
    assert (C-w*J)**2>w*((128*theta**2+16*theta**4)/h**3+4*(pi*w)**2*J)
    D=tau*C
    err=tau*w*J*(Q(1,6)-5/(8*pi**2))+D**2*(Q(1,24)-1/(4*pi**2))
    assert err+4*w*h<margin
    assert L<=Q(88,100)-w*eps-4*w*h
    assert L**2+sine**2>=1
    gain=L*(1-D**2/8)-sine*D/2
    print('duration',tau,'vector <',D/2,'overlap <',err,'tag >',gain)
    return err,gain
n=test(Q(4,10**6),Q(541,1000),Q(3,10**5),Q(2,10**12),5*10**9,Q(88,100)*Q(1398,10**8),Q(879,1000),Q(48,100))
b=test(Q(1,1000),Q(3,5),Q(2,100),Q(3,10**7),1400000,Q(88,100)*Q(98,10000),Q(865,1000),Q(51,100))
c=test(Q(1,100),Q(3,5),Q(18,100),Q(1,10**5),51000,Q(7,100),Q(748,1000),Q(67,100))
assert n[0]<Q(3,10**6) and n[1]>Q(86,100)
assert b[0]<Q(37,10000) and b[1]>Q(73,100)
assert c[0]<Q(7,1000) and c[1]>Q(55,100)
assert Q(88,100)*(Q(9,100)-Q(9,100)**3/6)>Q(7,100)
for pair in [n,b,c]:
    s=Q(997,1000)*Q(98,100)**3*pair[1]**2*Q(707,1000)/2
    R=Q(1415,1000)*Q(40,1000)/(s-Q(1415,1000)*Q(24,1000))
    print('radius upper in thousandths',int(R*1000)+1)
