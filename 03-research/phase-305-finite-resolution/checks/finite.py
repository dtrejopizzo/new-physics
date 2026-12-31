from fractions import Fraction as F
from math import factorial,comb,isqrt
def root(x):
 d=10**16
 a=isqrt(int(x*d*d))
 return F(a,d),F(a+1,d)
def up(x):return root(x)[1]
# Normalized even and odd templates
A=F(5,6); B=F(7,120); pi=F(22,7)
assert (1-F(1,40)+F(1,1920))**2+B/A<1+F(23,1000)
assert (1-F(1,40))**2+B/A*(1-F(1,56))**2>1
n,k=36000,14000
noise=F(1,8*n)
gain=F(3,4)
d=up(A*B)/6
a=2*pi/A*up(noise+F(1,4*k))/gain+F(23,3000)
b=3*pi/root(A*B)[0]*up(noise+d*d/(2*k))/gain+F(3,8)*F(3,70)
tail=F(1,9)+F(5,64)
assert sum(F(35)**j/factorial(j) for j in range(25))>10**10
risk2=tail+2*a*a+F(2,3)*b*b+F(1,10**10)
print('RMS upper millionths',1+int(up(risk2)*10**6))
# Chebyshev alternation: positive half with initial derivative -1
r=up(F(2))
nodes=[F(0),up(2-r)/2,r/2,up(2+r)/2,F(1)]
def moment(j):
 return -2*sum((-1)**(i+1)*(y**(j+2)-x**(j+2)) for i,(x,y) in enumerate(zip(nodes,nodes[1:])))/((j+1)*(j+2))
v=F(0);sq=0
for i in range(3,-1,-1):
 h=nodes[i+1]-nodes[i]
 w=v-(-1)**(i+1)*h
 sq+=2*h*(v*v+v*w+w*w)/3
 v=w
 assert abs(v)<F(1,4)

tv=F(0)
for j in range(6,16,2):
 tr=sum(comb(j,i)*up(F(1,(2*i+1)*(2*j-2*i+1))) for i in range(j+1))/2**j
 tv+=F(100000,3)*(abs(moment(j))+F(1,10**12))*tr/factorial(j)

tv+=F(100000,3)*3/factorial(16)
assert tv<F(17,1000)
assert sq-F(1,10**12)>F(1334,10000)**2
assert F(1334,10000)*(1-tv)>F(131,1000)
print('Collective TV < 0.017. Expected L2 risk > 0.131.')
assert risk2<F(453,1000)**2
