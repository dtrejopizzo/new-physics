from fractions import Fraction as F
N,M,h=100000,8192,F(1,65536)
assert N%4==0 and 316**2<N and 1096**2>12*N+8
assert M==2**13 and F(M*M+2,12)-F(M*M,20)<=F(M*M,24)
x=(F(22,7)/(M*h*316)+h*1096/2)**2
y=32*(M*h)**2/24
v=(F(139,100)-8*F(1,1000)-x-y)*(1-F(N//2,10**8))
assert v>F(134,100)>F(4,3)
print('gap bounds',x,y,'lower',v)
