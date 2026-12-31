from fractions import Fraction as F
eta=F(7,200)
s=2*eta-eta**2
N=25000
m=9
n=N//m
assert n*m<=N
z=(n+1)*s
pi=F(22,7)
passive=(2-F(1155,1000))*(1-N*eta**4/2)
for speed in (10,15,20,25,30,40):
    ramp=F(1,4)
    D=pi/2+ramp
    E=pi/4+ramp
    assert (D+E)/speed<1 and eta<F(1,3)
    B=1-(pi/2-1+ramp)/speed
    J=1-(D+pi/4-F(1,2)+ramp)/speed
    W=B**2*(2*J-eta)/(2-eta)
    assert 0<W<1
    V=16/W**2-1
    risk=4*(1/z+V*(1/z+3/z**2)+F(40,12*m*m))
    print(speed,'contrast floor ppm',int(W*10**6),'risk upper ppm',-(-risk*10**6//1))
print('passive lower ppm',int(passive*10**6))
