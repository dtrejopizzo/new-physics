from fractions import Fraction as F
def model(p,h,c,z):
    assert min(c,h-c,1-2*h+c)>=0
    # Condition on source rail 0 and independent single-rail rotations
    d=v=F(0)
    for i,j,r in [(0,0,1-2*h+c),(1,0,h-c),(0,1,h-c),(1,1,c)]:
        a=p+(1-p)*i
        b=(1-p)*j
        d+=r*a*b
        v+=r*(1-a)*(1-b)
    q=1-v-d
    w=[8*v+2*q,8*d+2*q,8*(v+d)+10*q,2*q]
    u=[2*p,2*p,6*p,2*p]
    assert sum(w)==16 and min(a-b for a,b in zip(w,u))>=0
    m=1+(w[1]-w[0])/8
    assert m==p+2*(1-p)*h
    assert 2-4*(w[0]+w[1])/16==q
    assert m*m-4*d==p*p-4*(1-p)**2*(c-h*h)
    return v,d,q,p*z
for i in range(1,21):
    for j in range(21):
        h=F(j,20)
        for c in (h*h,h,max(0,2*h-1)):
            model(F(i,20),h,c,1)
a=model(F(1,2),F(1,2),F(1,4),F(4,5))
b=model(F(2,5),F(1,2),F(3,16),1)
assert a==b
print('1260 settings; collision V D q px',*a)
risk=2*(F(32,9*40000)+4*(F(1,80000)+F(1,20000)))/F(9,10)**2
print('calibrated risk upper',risk)
assert risk<F(84,100000)
