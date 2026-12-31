from fractions import Fraction as F
def words(h,c):
    assert min(1-2*h+c,h-c,c)>=0
def test(a,d):
    t=1-a
    gap=min(t*t,4*d*t/(1+2*d))
    b=a+gap
    e=gap/(2*(2-a-b))
    assert 0<=e<=d
    pair=[]
    for p in (a,b):
        w=1-p
        h=F(1,2)
        c=h-(b-p)/(2*w*w)
        words(h,c)
        H=h+e if p==b else h-e
        C=2*e*((1-b)/w)**2
        words(H,C)
        pair.append((p+2*w*h,p*w*h+w*w*c,p*(a/p),2*w*H,w*w*C))
    assert pair[0]==pair[1]
    return (gap/(2*b))**2
for i in range(1,40):
    for j in range(41):
        test(F(i,40),F(j,40))
a=F(1,2)
floor=test(a,F(1,10))
n,l=66666,33334
pilot=2*(F(64,9*n)+F(16,9*l))/a**2
assert floor==F(1,64) and 12*pilot<floor
print('1599 matched pairs; blank floor, pilot upper',floor,pilot)
