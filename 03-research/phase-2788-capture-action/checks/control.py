from fractions import Fraction as F
l=F(65,10**7)
T=F(2172,1000)
A=(F(7,2)*T/40)**2/3
c=F(238,1000)
for slope,y in [(48,168),(32,752)]:
    assert F(slope,100)**2 < c*(1-F(y,1000)**2)
assert F(32,100)*F(35,100)<F(16,100)
assert F(64,100)+F(32,100)*F(35,100)==F(752,1000)
assert F(48,100)*F(35,100)==F(168,1000)
for n,root,goal in [(1,110,8875),(13,396,2074)]:
    a=n*A
    assert a<F(root,1000)**2
    D=F(112,1000)*(a-a*a/4+a**3/24)+2*F(root,1000)*l+l*l
    risk=1/(100000*c*D+(F(22,7)/F(35,100))**2)
    print(n,'action x1e9 upper',int(a*10**9)+1,'risk millionths lower',int(risk*10**6))
    assert risk>F(goal,10**6)
