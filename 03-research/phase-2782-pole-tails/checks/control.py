from fractions import Fraction as F
h=F(16,10000)
pole=F(1,50)
err=F(4,10**6)
gain=F(5,10**5)
diff=F(2,10**5)
g=1+gain+diff
assert 62*h<F(1,10)
assert 40+F(1,10)**3/2<41
assert F(122,100)*41<62
assert F(122,100)>1+F(3,5)**3
assert 40+F(35,10)**3/2<F(615,10)
assert F(615,10)*g*(2*pole/(pole-err)-1)<62
assert F(347,100)**2>12 and g*F(347,100)*(2*pole/(pole-err)-1)<F(35,10)
assert 2*22**2*40+6*40+18*62<41000
assert 62+pole*(F(122,100)**2*41000+41*8/h)<6000
warp=F(17,10**5)
assert 41**2*4*h**3/F(990)<warp**2
width=F(18,10)+warp+62*err
e=F(11,10000)
d=F(1,10000)
assert F(213,100)*(warp+62*err+gain*width)<e
assert F(213,100)*diff*width<d
tail=F(26,10**6)
assert (g*62*err)**2*(pole+err)/2<tail**2
b=F(4835,10**5)*F(996,1000)-F(112,1000)*(F(18,10)*e+e**2)-F(18,10)*tail-2*e*tail-tail**2
V=F(7856,10**5)+F(64,100)*(e+d)+(e+d)**2
bias=(F(64,100)+2*e)*d+d*d
x=F(35,80)
assert V/50400<F(13,10**4)**2
risk=(V*(F(1,39600)+(1+x+x*x)/50400)+bias*bias+2*bias*x*F(13,10**4))/b**2
print('slope floor ppm',int(b*10**6),'risk upper billionths',int(risk*10**9)+1)
assert risk<F(2044,10**6)
