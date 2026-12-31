from fractions import Fraction as F
# Erase the classical two-cell record. r=(3/4,1/4), s=(1/2,1/2).
K=F(2)
def gap(t):
    return sum(r*r/(F(1,2)+t*r) for r in [F(3,4),F(1,4)])-1/(1+t)
for t in [F(1,4),F(1),F(4)]:
    print('t',t,'tag risk loss',4*t*gap(t)/(K*(1+t)))
h=F(1,1000)
B=100
s=sum(gap(i*h)*10**10//1 for i in range(1,100001))*h/10**10
assert F('.12')<s-K*h<s+K*h+F(1,B)+F(1,10**8)<F('.15')
print('entropy drop lower and upper millionths',int((s-K*h)*10**6),int((s+K*h+F(1,B)+F(1,10**8))*10**6)+1)
