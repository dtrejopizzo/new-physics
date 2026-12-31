from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(1+isqrt(10**24*x.numerator//x.denominator),10**12)
eta=F(95,100)
gamma=F(1,50)
d=1-eta/(1-gamma)
amp=up(12*(1-d)/d)
slew=up((1-d)/d)*(F(22,7)*up(F(182))+gamma*up(F(12))/2)+amp**3/2
assert amp<20 and slew<4300
assert eta**2>F(9,10) and F(5,1000)+(1-eta)*F(1,20)<F(1,100)
a=F(65,100)
g=F(89,100)
W=F(11,10)/g/a
eps=F(8,10)/g/122
tau=F(1,1000)
def risk(j):
    drift=2*j*tau*W**(j-1)/(a*g)
    bias=(1+eps)**j-1
    return (up((3*W**2)**j/60000)+drift+bias)**2
tom=(6*risk(1)+9*risk(2))/4
ref=8*(up(F(1,5000))+2*tau)**2/(a*g)**2
total=(up(tom)+up(2*ref))**2
print('peak, slew, total risk ceilings millionths',*[int(x*10**6)+1 for x in (amp,slew,total)])
assert total<F(51,1000)
