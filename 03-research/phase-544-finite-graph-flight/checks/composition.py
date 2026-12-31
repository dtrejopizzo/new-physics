from fractions import Fraction as F
from math import ceil
pi=F(22,7)
T=10**14
w=F(1,8388608)
B=6*(4*256**2-1)
def degree(t):
    return ceil(2*t/F(3,16))
half=degree(1024+B*32*pi)
sorter=degree(2*10**9+255*pi*4096)
common=degree(4096+2*B*32*pi)
count=max(4*half+sorter,common)
length=ceil(count*pi/16)
D=T-2-2*length
b=F(4,10**8)
assert length+1<4*D
assert F(2*1520**2,3)/(w*D)**3 < b*b
e=24*b
A=(1-F(1,2*10**6))**4
H=F(71,100)*(A-e)**2
admit=2*e/(A-e)+F(29,10**8)/H
route=2*b*(pi/2+2)
total=admit+route+8*b+F(8,10**18)
assert H>F(7,10) and total<F(3,10**6)
print('maximum delay steps',count)
print('length upper',length)
print('joint event error upper ppb',ceil(total*10**9))
