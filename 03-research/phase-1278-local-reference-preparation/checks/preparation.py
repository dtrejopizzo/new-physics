from fractions import Fraction as F
eta=F(1,10**12)
e=F(1,10**5)
pi=F(22,7)
k=F(1,12)-1/(2*pi**2)
beta=F(249,1000)
assert 56*e<F(1,1000)
assert 4*beta**2+F(1,1000)<F(1,4)
assert 4*((F(1,2)+beta)*F(23,4))**2>70
upper=(F(1,2)-beta)**2*(k/4+484*(F(1,2**70)+eta))
w=F(747,1000)
b=F(291,1000)
assert F(251,1000)/(4*w)<b*b
lower=w*(F(1,2)-b)**2/(pi**2/16+8*(F(1,2)+b)**2)
assert upper<F(52,100000) and lower>F(57,10000)
assert lower>11*upper
# Complex rationals represented by pairs, checked for Pythagorean phases.
def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u
def conj(a):
    return a[0],-a[1]
def phase(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
cases=0
for i in range(1,31):
    d=phase(F(i,31))
    for j in range(-31,32):
        m=phase(F(j,31))
        p,q=mul(m,d),mul(m,conj(d))
        x,y=mul(p,conj(q))
        assert ((1-x)/2,-y/2)==mul(d,(0,-d[1]))
        assert ((p[1]+q[1])/2,-(p[0]+q[0])/2)==mul(m,(0,-d[0]))
        cases+=1
print(cases,"two-pulse identities")
print("A upper in millionths:",-((-upper*10**6)//1))
print("B lower in millionths:",lower*10**6//1)
print("Ratio lower in hundredths:",100*lower//upper)
for left in (-1,1):
    for right in (-1,1):
        assert 1-left+right-left*right==4*int(left==-1 and right==1)
        for x in (0,1):
            for z in (left,right):
                assert z**x*z**(1-x)==z
print("Conditional projector and density conjugation identities passed")
