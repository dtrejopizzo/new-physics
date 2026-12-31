from fractions import Fraction as F
D=192*32
assert 1+sum(2**i for i in range(5))==32
upper=F('0.275117')+100000*(F(22,7)/(D+1))**2
c=F(10,11)
d=(1+3*c/4)/2
L=(1+F(702352223,708495360))/2
m=5764
f=F(100000,16*m)
B=f*((7*d/c**2-8*(2*L-1)**2)/L**2-1)/2+100000*(1-L)**2/(4*L**2)
C=f*(F(3,2)+F(50,152)+(1+d/2)/(c*L)**2)
u=f/(8*32*(c*L)**2)
s=F('0.054')
drift=F(1,2500)
assert 1-F(22,7)**2/(2*32**2)>F('.99')
assert F('0.96')*(s-drift)**2*64*m/42>24
assert 42/(64*F(m))<F('0.011')**2
extra=F('0.006')+6400000/F('2.7')**24+F('0.9')*(2*s+drift)**2
assert (1+1/L)/2<F('1.01')
h=-B-(32-16*c*c*(2*L-1)**2)*u-upper-100000*F('1.01')*drift**2
assert h>0 and 16*m+96+7680==100000
total=C+(12-2*c*c*(2*L-1)**2)*u+9*u*u/h+extra
print('scaled total upper millionths',(total*10**6).__ceil__())
assert total<F('3.94')
assert 16*m==92224 and D==6144
assert F(63,10000)**2*(1-F(63,10000)**2/6)**2*100000>F('3.94')
for j in range(D):
    digits=[j%192]+[(j//(192*2**i))%2 for i in range(5)]
    assert digits[0]+192*sum(2**i*digits[i+1] for i in range(5))==j
    assert sum(d*size for d,size in zip(digits,[1,192,384,768,1536,3072]))==j
print('all charge labels checked',D)
