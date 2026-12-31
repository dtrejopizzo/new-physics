from fractions import Fraction as F
# Integrals on (0,1) of normalized powers x^(-a) (1-x) via expansion.
def moment(a,p):
    assert p*a<1
    norm=(1-a)*(2-a)
    if p==1:return norm*(1/(1-a)-1/(2-a))
    assert p==2
    return norm**2*(1/(1-2*a)-2/(2-2*a)+1/(3-2*a))
a,b=F(1,4),F(3,4)
assert moment(a,1)==moment(b,1)==1 and 2*b>1
assert moment(a,2)==F(147,80)
print(moment(a,2),2*b)
