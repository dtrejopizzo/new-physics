from fractions import Fraction as Q
for d in range(2,51):
    c=Q(d-1,d)
    assert d*d*(d+1)**2*c*c==(d*d-1)**2
for r in range(101):
    assert Q(1,48*(r+4))>=Q(1,48*(r+2)**2)
p=Q(1,4)
eps=Q(1,10**12)
L=1-Q(4,3)*Q(39,10000)
lo=(p*L*(1-eps)-2*eps)**2/(p*(p*L+eps))
hi=Q(191,192)+eps/p
assert lo-hi>Q(8,10**6)
assert (2+3*Q(1,60))/5==Q(41,100)<Q(16,39)
print('variance factors, short-delay margin above 8e-6, long-delay reversal OK')
