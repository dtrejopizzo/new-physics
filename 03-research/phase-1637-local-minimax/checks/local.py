from fractions import Fraction as F
n=25000
t=F(19,20)
eps=16*n*(F(1,9*94**9)+F(1,2**80))
U=F(1920,n)/t**8+eps*(F(182)/t**8+4)**2
for j in (1,5,10,12,15,20):
    c=F(j,10000)
    h=c/10
    H=n*((15-F(1,44))*t**8+27*eps)/(128*(1-c))
    b=1-n//2*(h/(1-c))**2
    s=n/(128*(1-c))
    assert s<200 and s*h*h<1 and H<45**2 and b>0
    d=16000*h*h
    assert 27*s**3<16000**2
    gain=1/(U+h*h)
    cap=(H+90*d+d*d)/(225*b)
    print(j,int(gain*10**6),-(-cap*10**6//1),(gain-cap)*h**4*10**21//1)
