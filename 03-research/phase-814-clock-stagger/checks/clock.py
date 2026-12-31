from fractions import Fraction as F
from itertools import product
# Example time in units of gap, phases in pi units
d=F(1,3)
w=F(1,4)
a=2
guard=13
assert d*(a-w)>=F(1,4)+d*w/2
assert d*(guard-w)>=4
assert d*(1+a-w)>=F(2,3)
n=6250
T=F(2,5)
assert 16*n==100000
risk=64/(n*T*T*F(1,4))
assert risk==F(32,125)
print('electrons',16*n,'risk',risk,'reward',1-risk/4)
# Total frequency per frame and coefficient of outer random angle
hist={}
for i,j,k,l in product(range(-1,2),repeat=4):
    if i+j+k+l:
        continue
    q=k+l
    h=j+k+2*l
    if abs(q)==2:
        assert abs(h)==2
    hist[q]=hist.get(q,0)+1
print('surviving total-zero words',sorted(hist.items()))
