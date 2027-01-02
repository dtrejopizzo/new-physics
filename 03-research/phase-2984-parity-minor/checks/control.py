from fractions import Fraction as Q
pi=Q(22,7)
def test(w,h,eps,tau,C,root):
    theta=pi+eps
    J=4*theta**2/h
    assert C**2>w*((128*theta**2+16*theta**4)/h**3+4*(pi*w)**2*J)
    D=tau*C
    assert root**2>=w*(8*h+eps**2)
    top=(root+D/2)**2/2
    spec=2*pi**2*w**3/36+tau*(w*J*(Q(1,6)-5/(8*pi**2))+2*pi*w*w*theta)+D**2*(Q(1,24)-1/(4*pi**2))
    gain=1-top-spec
    s=Q(997,1000)*Q(98,100)**3*gain**2*Q(707,1000)/2
    assert gain>0 and s>Q(1415,1000)*Q(24,1000)
    R=Q(1415,1000)*Q(40,1000)/(s-Q(1415,1000)*Q(24,1000))
    print('gain lower (millionths)',int(gain*10**6),'radius upper (millionths)',int(R*10**6)+1)
test(Q(541,1000),Q(4,10**6),Q(3,10**5),Q(2,10**12),5*10**9,Q(42,10000))
test(Q(3,5),Q(1,1000),Q(2,100),Q(3,10**7),1400000,Q(71,1000))
test(Q(3,5),Q(1,100),Q(18,100),Q(1,10**5),51000,Q(26,100))
