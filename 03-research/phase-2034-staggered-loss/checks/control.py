from fractions import Fraction as F
b=F(54,1000)
s=F(9,10)*F(19050,10**6)
lo=b+F(9,10)*F(214922,10**6)
hi=b+F(9,10)*F(214927,10**6)
w=F(4,5)
def info(t,p):
    x=(p+b)/2
    z=b*p
    u=1-(1+t)*x+t*z
    h=-(1+t)/2+t*b
    l=(1+t)*x-2*t*z
    assert t*(x-z)*(x-t*z)-t*(p-b)**2/4==t*z*u
    return h*h/u+t*b/p+((1-t)**2/4+t+t*(b/p)*(u+p*h)**2/u)/l
for p in [lo,hi,lo-s*w,hi+s*w]:
    x=(p+b)/2
    assert info(F(0),p)==1/(4*x*(1-x))
    assert info(F(1),p)==1/(p*(1-p))
for t in [F(14,100),F(15,100),F(16,100)]:
    center=max(info(t,p) for p in (lo,hi))
    edge=max(info(t,p) for p in (lo-s*w,hi+s*w))
    assert edge>=center
    risk=1/(100000*s*s*(7*center+3*edge)/10+F(987,100)/w**2)
    print('early transmission',t,'lower millionths',risk*10**6//1)
    if t==F(15,100): assert risk>F(11187,10**6)>F(11100,10**6)
    if t==F(16,100): assert risk<F(11100,10**6)
