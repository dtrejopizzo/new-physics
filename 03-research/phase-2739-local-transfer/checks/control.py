from fractions import Fraction as F
D=F(1,100000)+4*F(1,1000000)
d=2*D/(F(1,4)-D)
low=F(88209,493184)-6*d
high=F(1,16)+6*d
assert low>F(28,10)*high
def fisher(x,y):
    return sum(F((a-b)**2,2*(a+b)) for a,b in zip(x,y) if a+b)
x=[F(1),F(0),F(0)]
y=[F(0),F(1),F(0)]
assert fisher(x,y)==1
assert 1-fisher([1-d,0,d],[0,1-d,d])<=6*d
print(D,d,low,high,low/high)
