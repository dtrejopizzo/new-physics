from fractions import Fraction as F
tau=F(4,5)*(1-F(1,10**7))
p=3*F(4,5)*F(1,10**7)/(1-tau)
assert p<F(2,10**6)
for w,m,low,high in [(tau**2/2,tau**2/2,99,101),(tau-tau**2/2,tau**2/2,66,67)]:
    assert (m-2*p)/(w+2*p)>F(low,100)
    assert (m+2*p)/(w-2*p)<F(high,100)
assert tau-4*p>F(79,100)
l=F(66,100)*F(99,100)
def gain(k):
    return F(2,3)*(l+k)**2-k*k
g=min(gain(k) for k in [F(66,100),F(101,100)])
assert g>l*l
net=F(76,100)*(F(79,100)*g+F(21,100)*l*l)-F(67,100)**2
print('net lower bound per triggered first slot',net)
assert net>F(1,25)
