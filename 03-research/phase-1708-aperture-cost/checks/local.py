from fractions import Fraction as F
pi=F(314,100)
c=F(16,15)
tail=4/pi**2*(c*c/(3*4**3)+32/(3375*pi*pi))
t=tail/(1-tail)
x=t*t/6
def overlap(n):
    assert n%100==0
    return (1-n//100*x)**200
print('tail, t upper billionths',*[int(v*10**9)+1 for v in (tail,t)])
for n in [100000,1000000,1100000,1200000]:
    print(n,int(overlap(n)*10**6))
assert overlap(100000)>1-F(1,2)**2
assert overlap(1000000)>1-F(98,100)**2
assert F(1,2)-1/(8*pi)-c*(F(22,7)*F(21,10)/100+F(1,4))>F(1,10)
assert F(54,100)*(2*F(54,100)-1)/3>F(1,80)
assert overlap(1200000)>1-F(98,100)**2
assert overlap(100000)>1-F(49,100)**2
assert sum(F(21,10)**j/__import__('math').factorial(j) for j in range(9))>8
