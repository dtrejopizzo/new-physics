from fractions import Fraction as F
pi=F(22,7)
M,J=12000,10**8
for ticks,B in [(76,12*pi/5+F(6,100)),(26,pi/2),(104,7*pi/2),(65,2*pi)]:
    t=F(ticks,100000)
    assert t>=2*F(M,J) and M*(t-F(M,J))>=B
for name,t,d,T in [('direct',347,0,14000),('echo',386,65,21000)]:
    assert t==2*76+26+104+(104 if d else 65)
    err=292*F(d,T)**2+F(39,4)*F(t,T)**2+F(9,10000)
    assert F(999,1000)**3-err>F(99,100)
    assert F(t+250+(1400 if d else 0),100000)<F(1,49)
    print(name,'error upper millionths rounded up',err*10**6//1+1)
assert F(65,100000)*100/F(14,100)<F(465,1000)
assert F(15938)<F(14,100)*74/F(65,100000)<15939
