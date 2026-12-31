from fractions import Fraction as F
k=F(25,199)
s=F(2,5)
assert 3*s>1 and 5*s*s<=1
assert (1+3*s)/4-F(1,2)==F(1,20)
t=F(1,10)
ratio=1+(1-k)**2*t*t/(1-k*k*t*t)
print('distance',F(1,20),'symmetric constant',199,'one-endpoint upper',199/ratio)
assert 199/ratio<199
assert 5*447213**2<10**12<5*447214**2
print('s endpoint outward millionths',447213,447214)
# 2R on the active two-dimensional slice for the balanced output pair
# diagonal block of (2R)^2 - 2R
for u in (s,F(1,2)):
    a=(1+u)/2
    assert a*a+u*u-a==(5*u*u-1)/4
    print('balanced defect',u,a*a+u*u-a)
# tangent remainder for lambda/(Q+Delta lambda) at 1/2 after clearing denominators
Q,D=F(87,1250),F(1,50)
# low-to-high polynomial multiplication
def mul(a,b):
    return [sum(x*y for i,x in enumerate(a) for j,y in enumerate(b) if i+j==k)
            for k in range(len(a)+len(b)-1)]
h=Q+D/2
p=mul([h/2-Q/2,Q],[Q,D])
p[1]-=h*h
assert p==[Q*D*x for x in mul([F(-1,2),1],[F(-1,2),1])]
print('cleared tangent remainder',p)

