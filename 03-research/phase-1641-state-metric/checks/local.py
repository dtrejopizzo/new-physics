from fractions import Fraction as F
t=F(19,20)
g=F(726,3125)
r=(F(1,9*134**9)+F(1,2**80))*19/1249
def penalty(x): return (1-x)**2/(1+x)
for c in [F(9,1000),F(12,100),F(16,100)]:
    a=c/30
    x=c+a
    y=x/2
    z=a
    cap=2/(1-x*x)+1/(1-y*y)+12/(1-z*z)-g*penalty(x)
    for n in (25000,10**9,10**10,10**11):
        U=1920/t**8+16*r*(182/t**8)**2+n*2*32**2*(182/t**8)**2*16**16*r**16
        L=(1-16*n*r)*225/(cap*t**8/128+270/(a*a*n))
        print(c,n,-(-cap*10**6//1),-(-U*1000//1),L*1000//1)
# Only the two outer diagonals already cost more than the gap.
assert 16*128>25000*t**8*g**2
# Full sum 5/2 + 8 + 4 sqrt(2), lower rational.
k=F(21,2)+4*F(1414,1000)
assert F(1414,1000)**2<2
assert 4*k*k*128>25000*t**8*F(283,100)**2
print("required gap exceeds 2.83")
for i in range(11):
    for j in range(-9,10):
        for m in range(-9,10):
            for l in range(-10,11):
                a,x,y,v=F(i,10),F(j,10),F(m,10),F(l,10)
                b=a*x*v+(1-a)*y
                lhs=(1-x*v)*(1+b)-a*(v*v-(x*v)**2)
                assert lhs==a*(1-v*v)+(1-a)*(1-x*v)*(1+y)
                assert lhs>=(1+b)*penalty(max(abs(x),abs(y)))*(1-a*v*v)
print("scalar residual checks OK")
