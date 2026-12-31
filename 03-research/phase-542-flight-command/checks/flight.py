from fractions import Fraction as F
T=10**14
w=F(1,8388608)
pi=F(22,7)
# flight geometry: coefficients of T in lower derivative bounds
assert 16-10*F(5,4)>3
assert 10*F(4,5)-5==3
assert 10*T+1 <=4*(3*T-2)
assert F(10*T+1,4)+F(T,4)<3*T
assert 2+3*F(2,5)*2+(F(2,5)+3*F(2,5)**2)*2<10
assert 4+3*F(2,5)*2<10
b=F(4,10**8)
assert F(2*1520**2,3)/(w*(T-2))**3<b*b
e=16*b
A=(1-F(1,2*10**6))**4
H=F(71,100)*(A-e)**2
probe=2*e/(A-e)+F(29,10**8)/H
route=2*b*(pi/2+2)
total=probe+route
assert H>F(7,10) and total<F(4,10**6)
for label,x in [('probe',probe),('route',route),('joint',total)]:
    print(label,'upper ppb',1+int(x*10**9))
print('command and ramp allowance',4*T)
print('full schedule',17*T)
