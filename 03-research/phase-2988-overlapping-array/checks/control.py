from fractions import Fraction as Q
pi=Q(22,7)
w=Q(3,5)
a=pi**2*w*w/36
assert (pi**2*w**2/6)**2<180*(1-a)**2*Q(1,20)**2
s=Q(997,1000)*Q(98,100)**3*Q(707,1000)/2
def replay(h,tau,d,K):
    assert 1-(1-Q(1,20)**2)*(1-26*h/35)<d*d
    assert 24/h**3<K*K*(1-44*h/35)
    assert Q(708,1000)**2>Q(1,2)
    print('duration',tau,'h',h,'peak, slew upper',int(pi/tau)+1,int(pi*pi/tau**2)+1)
    for L,D,edge in [(913,5,5),(838,210,70),(741,255,220)]:
        b=Q(775,1000)*Q(D+edge,1000)
        tag=Q(L,1000)-2*d*d-2*b*d-2*tau*K*Q(708,1000)
        radius=Q(1415,1000)*Q(32,1000)/(s*tag**2-Q(1415,1000)*Q(16,1000))
        assert 0<radius<1 and tag>0
        print('tag lower',tag,'radius upper thousandths',int(radius*1000)+1)
replay(Q(4,1000),Q(3,10**7),Q(74,1000),19420)
replay(Q(25,1000),Q(1,10**5),Q(146,1000),1260)
