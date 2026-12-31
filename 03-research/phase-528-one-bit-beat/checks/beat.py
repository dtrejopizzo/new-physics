from fractions import Fraction as F
d=255
pi=F(22,7)
n=[j*j%509 for j in range(d)]
rho=pi*pi/(3*32**2*30)
assert rho<F(11,1000)**2
R=F(23,24)*F(15,16)*(1-F(1,3200))
sinc=1-(pi/d)**2/6
contrast=F(254,255)*(1-rho)*2/pi*R*sinc-2*F(11,1000)-rho
timed=(1+F(16,25)*contrast)/d
counts=[0]*509
for i in n:
    for j in n:
        counts[abs(i-j)]+=1
assert counts[0]==d
slope=sum(F(2*2036*32*counts[k],32*k-1) for k in range(1,509))/d**2
for v in (F(1,50000),F(1,100000),F(1,200000)):
    upper=F(1,d)+F(16,25)*v*slope
    print(v,'port floor ppm',int(upper*10**6),'timed floor ppm',int(timed*10**6))
v=F(1,100000)
upper=F(1,d)+F(16,25)*v*slope
assert upper<F(4518,10**6)
assert timed>F(5294,10**6)
assert timed>F(117,100)*upper
assert F(1,d)+F(16,25)*F(1,50000)*slope < timed
assert (8*pi)**2*(509**2-1)/12+1 < 80*65152*3
assert 8*2000000 < 2**24
tail=((65152*pi+40)/2000000)**2
finite=timed-F(16,25)*(F(4,32*3)+2*tail)/d
assert finite>F(5,1000)
print('finite floor ppm',int(finite*10**6))
