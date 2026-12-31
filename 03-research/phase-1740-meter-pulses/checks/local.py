from fractions import Fraction as F
n=12
M=2**n
for q in range(-M//2,M//2):
    j=q+M//2
    assert (j^(M-1))-M//2==-1-q
    for sign in (-1,1):
        assert sum(sign*2**k*((j>>k)&1) for k in range(n))%M==sign*j%M
zz=n*(n-1)+n
local=2*n+2+2*n*(n-1)
# One ZZ per momentum bit implements the controlled phase plus one local Z.
local+=n
assert (local,zz)==(302,144)
seq=1100*(local+7*zz)+1600*24
eps=F(16,10**6)
x=8*eps
tail=x**3/6/(1-x/4)
delta=seq*tail+F(1,10**6)
c=F(250*249,251*252)
R=F(11,5)
assert F(2048,1100)**2+1/c**2<R**2
risk=F(25174,10**9)+(R+1)**2*delta/75+2*F(25,10000)*2*R*delta+(2*R*delta)**2
print('sequences, pulse windows',seq,5*seq)
print('block TV upper in trillionths',int(delta*10**12)+1)
print('risk upper in trillionths',int(risk*10**12)+1)
assert risk<F(1,38875)
# Common vs differential area errors, vector coefficients in toggling frame
for theta_pi in [F(1,2),-F(1,4),F(1,4096)]:
    cosine=-theta_pi/2
    assert theta_pi+2*cosine==0
    assert theta_pi*(1+eps)+2*cosine==theta_pi*eps
print('full block equal residual allowance per pulse',F(1,10**6)/(5*seq))
