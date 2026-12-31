from fractions import Fraction as F
from itertools import product
def sq(v):
    return sum(x*y/F(i+j+1) for i,x in enumerate(v) for j,y in enumerate(v))
def deriv(v):
    return [i*x for i,x in enumerate(v)][1:]
def reset(p,v):
    return [p,4*v,-3*p-8*v,2*p+4*v]
g=2*F('.25')/F('.24996')-1
for slope in range(-2,3):
    A=F(1,4)
    B=F(slope,4)
    l=F('1.1')
    blocks=[(2*l,[A-B*l,2*B*l]),(F(4),reset(A+B*l,B)),(F(4),reset(A-B*l,-B))]
    mass=sum(h*sq(v) for h,v in blocks)
    cost=sum(sq(deriv(v))/h for h,v in blocks)
    assert g**2*cost<F("1.16")
    assert g**4*mass*cost<(4*F("3.14")*F(".14"))**2
    assert g**2*sum(sq(deriv(deriv(v)))/h**3 for h,v in blocks)<F("1.06")
# sinc eighth power, dimensionless argument
assert 2*F(5,6)**8<F(1)
assert F(3,2)*(1-F(3,4)**2/6)**8>F(1,2)
tail=F(4,7*4**7)
vac=(tail/128)**2*F(16,13)/6
assert vac<F(1,10**6)**2
g=2*F('.25')/F('.24996')-1
assert g**2*F(3437,3000)<F('1.16')
assert F('1.16')/48<F('.156')**2
assert F('1.06')+F('.801')**2*F('1.16')<F('1.81')
assert F('1.81')*F(27,256*8**3)/6<F('.0079')**2
tau=F(64,10**6)
assert vac+(F(1,10**6)+tail+F('.0079'))**2<tau
D=F('.801')
C=D*F(15,4)/F('.19996')+3*D**2+D**3
mu=F('.187')
W=F(40,31)
for cap in (1,):
    overflow=tau
    eps=F('.000048')+2*tail+2*C/32**3+overflow
    bias=F(5,4)*(F(3,32768)+W*eps)
    # thresholding can increase a cancelled signed sum
    V=F(25,16)*W**2*(1+3*tau+tau**2)
    risk=4*(V/(F(".9")*mu**2*50001)+10*bias**2/(F("1.9")*mu**2))
    print("sea cap and error ppm ceilings",64,-(-eps*10**6//1))
    assert risk<F('.01')
    print("threshold MSE ceiling ppm",-(-risk*10**6//1))
