from fractions import Fraction as F
for D in (4,8,16,32,64):
    N=D*D-D-1
    ss=sum((F(1,D**6*2**j) for j in range(1,N+1)),F(0))
    d=1-2*D*D*ss
    assert 0<d<=1 and ss<=F(1,D**6)
    assert d/(4*D*D)+ss/2==F(1,4*D*D)
    assert F(3,2)+F(3,D**3)<2
    assert F(N,512*D*D)>F(1,1024)
    print(D,"equal squared strengths and inverse lower bound passed")
