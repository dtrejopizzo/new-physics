from fractions import Fraction as F
def atan(x,n):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
x=(16*atan(F(1,5),12)-4*atan(F(1,239),13))/1392
y=(16*atan(F(1,5),13)-4*atan(F(1,239),12))/1392
rl=x*x-x**4/12
ru=y*y-y**4/12+y**6/360
p=F(4,5)
for n in (99948,99949):
    a=1/((n+1)*p)
    b=a/((n+2)*p)
    c=b/((n+3)*p)
    low=a*(1-F(1,5)**30)+F(3,4)*b*(1-F(1,10**18))-3*c
    high=a+F(3,4)*(b+3*c)+F(15,1)*6*c
    l=rl+(1-rl/2)*low
    u=ru+(1-ru/2)*high
    print(n,int(l*10**14),int(u*10**14)+1)
    target=F(176,10**7)
    assert l>target if n==99948 else u<target
    assert (n+3)*F(1,5)**40<F(1,10**18)
for n in (0,1,4,99999):
    d=1391
    for q in range(1,n+d):
        assert min(q,n+1)>max(0,q-d+1)
print('All neighboring charge links checked at the maximum prefix')
