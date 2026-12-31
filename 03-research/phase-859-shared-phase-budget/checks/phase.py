from fractions import Fraction as F
c=F(10,11)
d=(1+3*c/4)/2
L=(1+F(702352223,708495360))/2
m=5769
f=F(100000,16*m)
B=f*((7*d/c**2-8*(2*L-1)**2)/L**2-1)/2+100000*(1-L)**2/(4*L**2)
C=f*(F(3,2)+F(50,152)+(1+d/2)/(c*L)**2)
u=f/(8*32*(c*L)**2)
s=F('0.054')
assert F('0.96')*s*s*64*m/42>24
assert 42/(64*F(m))<F('0.011')**2
extra=F('0.006')+6400000/F('2.7')**24+F('0.9')*(2*s)**2
for D in (2048,2560,3072):
    h=-B-32*u-100000*(F(22,7)/(D+1))**2
    assert h>0
    bound=C+12*u+9*u*u/h+extra
    print(D,'upper millionths',(bound*10**6).__ceil__())
x=F('3.14')/500
assert 100000*(x-x**3/6)**2>F('3.94')
assert D==3072 and bound<F('3.94')
assert 16*m+960*8+16==100000
assert 16*192+1>=D
