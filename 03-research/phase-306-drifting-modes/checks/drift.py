from fractions import Fraction as F
from math import isqrt
def up(x):
 return F(isqrt(int(x*10**20))+1,10**10)
def mom(j):return F(1,2**j)*(F(1,j+1)-F(1,j+33))
def norm(j):return mom(j)-2**32*mom(j+32)
A=mom(0)**2/norm(0)
B=mom(2)**2/norm(2)
r=F(1,2)
C=mom(2)/(2*mom(0));S=mom(4)/(6*mom(2))
R=r*B/A
assert 2*C-R*(1-S)**2<F(1,25)
assert (1-C+C/48)**2+R<=1
assert C+S<F(64,1000) and 2*S<F(48,1000)
assert (1-r)*B/9<F(1,200)
N=100000
n,z,k,f=map(lambda i:F(i,100),[56,14,22,8])
pi=F(22,7)
a=2*pi/A*up((F(1,4)/n+F(17,100)*(1/k+F(1,36)/f))/N)/F(3,4)+F(1,75)
b=3*pi*up(1/(A*B*r))*up(F(1,4)/n/N)+F(3,8)*F(64,1000)
K=F(3,2)*up(F(5,2))*pi/((1-r)*B)
J=up(F(5,2))*2*pi/A
var=(K*K*F(18,100)/z+J*J/4/n+K*K*F(17,100)/k)/N
l=F(1,10)
g=up((1-l)**2*F(5,32)+l*l*var/F(81,100))+l*(up(F(5,32))/9+F(46,1000)*10/9)
risk=2*a*a+F(2,3)*b*b/(1-6*F(1,5)**2)+g*g+F(1,9)-F(5,64)+F(1,10**8)
print('RMS upper millionths',1+int(up(risk)*10**6))
assert risk<F(44,100)**2
assert F(17,100)*(1/k+1/f)<3
assert up(F(5,2))*F(3,2)*F(48,1000)*F(2,5)<F(46,1000)
assert F(27,10)**20>10**8
assert n+z+k+f==1
