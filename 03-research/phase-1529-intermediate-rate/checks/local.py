from fractions import Fraction as F
tests=0
for t in (F(2),F(3),F(5,2),F(8)):
    for s in (F(3,5),F(5,8),F(4,7)):
        p=1-s
        y=p/s
        if t*y<=1: continue
        for i in range(21):
            x=F(i,20)
            u=x+(1-x)*y*y
            assert (1-x)*y*p+x*s==s*u
            assert (1-x)*(1-y)==s*(1-u)
            assert (1-x)*p+x*p==p
            # entropy identity after grouping the two rotated populations
            assert (1-x)*y+x==s*u+p
            tests+=1
for f in (F(2,3),F(3,5),F(4,7),F(37,72)):
    a,b=f.numerator,f.denominator
    for j in range(100):
        assert sum(((j+1)*a+k)//b-(j*a+k)//b for k in range(b))==a
        for k in range(b):
            idx=((j+1)*b-k+a-1)//a-1
            assert (idx*a+k)//b==j and ((idx+1)*a+k)//b==j+1
            assert abs(idx-j/f)<=2/f
print(tests,'exact branch checks; four rational floor systems verified')
# s=3/5, y=2/3, t=2. Stationary odds 2*(3/4)^3.
u=2*F(3,4)**3/(1+2*F(3,4)**3)
x=(u-F(4,9))/F(5,9)
assert 0<x<F(1,8)
def ln(a):
    z=(a-1)/(a+1)
    assert abs(z)<=F(1,2)
    return 2*sum(z**(2*i+1)/(2*i+1) for i in range(32))
# Individual log tail <=2*(1/2)^65/(65*(1-1/4)) < 1e-20.
for name,b in [('disk',F(1,8)),('universal',x)]:
    v=b+(1-b)*F(4,9)
    n=(F(2,5)-b)*ln(F(4,3))-F(3,5)*(v*ln(v*F(3,2))+(1-v)*ln((1-v)*3))
    error=F(1,10**18)
    lo=(n-error)/(ln(F(2))+error)
    hi=(n+error)/(ln(F(2))-error)
    print(name,'rate millionths between',int(lo*10**6),1+int(hi*10**6))
