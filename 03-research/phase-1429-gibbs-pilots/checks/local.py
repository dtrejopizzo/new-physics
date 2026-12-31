from fractions import Fraction as F
l,m=F(66,227),F(146,227)
k2=3*l*l+m*m
eta,gamma=F(9801,10000),F(98505,100000)
v=F(49,50)
def response(t):
    P,A,B=(1-t)**2/8,(1-t*t)/8,(1+t)**2/8
    R=P
    V=P+A*3*l*l/2+3*l*l*(1-eta)*(5*A+3*B)/8
    for mass,w,sign in [(B,F(1,4),1),(A,F(3,4),-1)]:
        h=(3*l*l*(1-w)+sign*3*l*m*gamma/2+m*m*w*eta)/2
        d=sign*3*l*gamma/4+m*w*eta+(1-eta)*w
        R+=mass*d
        V+=mass*(h+k2*w*eta/2+(1-eta)*w)
        assert 0<d<1
        if sign==1:right=P+B*d
        else:right-=A*d
    return v*R,V,right
def controls(i):
    x,y,z=[response(F(j,100))[i] for j in [89,90,91]]
    return x,2*y-(x+z)/2,z
assert min(controls(2))>0
G=response(F(9,10))[0]
e=max(abs(a/G-1) for a in controls(0))
q=max(controls(1))/(2936*G**2)
d=F(13,100)
s=d*(1+e)
bias=e*d+e*(2+e)*d*d/2+d**4/8
var=q/2+(2*s*s*q+q*q)/4
base=F(134598,10**9)*50/47
root=F(11967,10**6)
assert root**2>base
mix=F(91,100)**193
risk=(root+bias/10)**2+var/100+(mix+F(1,10**8))/25
assert k2==F(34384,51529)
assert risk<F(155433,10**9)
assert 100*risk<97*F(160365,10**9)
print('upper bounds in billionths (outward)')
for name,x in zip('gain_error run_variance bias correction_variance signal mixing risk'.split(),[e,q,bias,var,base,mix,risk]):
    print(name,-(-x*10**9//1))
