from fractions import Fraction as F
from math import comb
D=comb(20,10)
w=[1,99,1926,12474,31626,31626,12474,1926,99,1]
for j in range(11):
    assert ([0]+w)[j]+(w+[0])[j]+252*(j==5)==comb(10,j)**2
h=F(2*sum(w),D)
assert h==1-F(252,D)
def accept(p):
    return (1-p)**959*(1+959*p)
p=F(19,3840)
l=1-14*p/(8*h)
L=(1+l)/2
c=F(10,11)
d=(1+3*c/4)/2
f=F(100000,92320)
C=f*(F(3,2)+F(50,152)+(1+d/2)/(c*L)**2)
B=f*((7*d/c**2-8*l*l)/L**2-1)/2+100000*(1-L)**2/(4*L*L)
assert C<F('3.86') and B<0 and l>F('.9913')
assert accept(p)<F('.05') and accept(h/3500)>F('.96')
assert 2*F(13,8)**2+2/(c*L)**2<16 and F('.96')**2>F('.92')
print('h',h,'l',l,'upper',C,'radius term',B)
for u in (p,h/3500):
    print('pass floor in millionths',int(accept(u)*10**6))
