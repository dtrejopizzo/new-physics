from fractions import Fraction as Q
pi=Q(22,7)
h=Q(1,1000)
tau=Q(1,10**8)
a=pi*pi*Q(3,5)**2/36
assert (pi*pi*Q(3,5)**2/6)**2<180*(1-a)**2*Q(1,20)**2
assert 2*h*Q(13,35)<Q(28,1000)**2
norm2=1-2*h*Q(22,35)
assert 24/h**3 < 156000**2*norm2
assert pi/tau<315000000 and pi**2/tau**2<10**17
scale=Q(997,1000)*Q(98,100)**3*Q(707,1000)/2
d=Q(78,1000)
for L,D,edge in [(913,5,5),(838,210,70),(741,255,220)]:
    b=Q(775,1000)*Q(D+edge,1000)
    lower=Q(L,1000)-2*d*d-2*b*d-2*(tau*156000+Q(28,10000))
    rad=Q(1415,1000)*Q(32,1000)/(scale*lower**2-Q(1415,1000)*Q(16,1000))
    print('tag lower',lower,'radius ceiling in thousandths',int(rad*1000)+1)
seam=Q(1,10**6)
assert pi**2*2*seam*Q(13,35)/norm2<Q(28,10000)**2
assert 2*16*seam*(Q(1,16))==2*seam
