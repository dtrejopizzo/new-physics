from fractions import Fraction as F
a=F(1,10**6)
gain=F(100007,100000)
pole=F(2,100)
tail=F(65,10**7)
assert (62*a*gain)**2*(pole+a)/2<tail**2
width=F(18,10)+F(17,10**5)+62*a
e=F(7,10000)
d=F(1,10000)
assert F(213,100)*(F(17,10**5)+62*a+width/20000)<e
assert F(213,100)*width/50000<d
b=F(4835,10**5)*F(996,1000)-F(112,1000)*(F(18,10)*e+e**2)-F(18,10)*tail-2*e*tail-tail**2
V=F(7856,10**5)+F(64,100)*(e+d)+(e+d)**2
bias=(F(64,100)+2*e)*d+d*d
x=F(35,80)
assert V/50400<F(13,10**4)**2
risk=(V*(F(1,39600)+(1+x+x*x)/50400)+bias*bias+2*bias*x*F(13,10**4))/b**2
print('slope floor ppm',int(b*10**6),'risk upper billionths',int(risk*10**9)+1)
assert risk<F(2044,10**6)
D=F(142,100)*tail+tail**2
cost=4*D/(1-F(78,100)**2)**2
floor=1/(1/F(2044,10**6)+16000*cost)
print('oracle floor billionths',int(floor*10**9))
assert risk+F(1,10**9)<floor
assert F(1000,160)<F(92,10)
assert 80/(F(218,100)*(pole+a))>100
assert F(1,2)**100<F(1,10**30)
assert 100000*100*F(1,10**30)<F(1,10**9)
