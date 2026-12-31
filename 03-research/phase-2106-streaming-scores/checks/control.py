from fractions import Fraction as F
N=100000
p=5623
assert p**4<=N**3<(p+1)**4
m=p//24*24
b,unused=divmod(N-2*p,m)
assert 25**8<=m**3<=26**8
bits=40
D=2*m*2**bits+1
tv=F(3*b*m,4*25*2**bits)
R=F(57,1000)
assert R**4*N>=1
assert sum(F(5**j, __import__('math').factorial(j)) for j in range(11))>128
tail=F(6*b,2**70)
step=F(1,1000)
rounding=F(3,1)/F(17,100)*F(7,4)*step/(2*m)
assert 4*R**2*(tv+tail)<(F(9,10**6)-rounding)**2 and rounding<F(9,10**6)
print('pilots data unused batch size count',2*p,m*b,unused,m,b)
print('bits per register, total, outcomes per read',(D-1).bit_length(),3*(D-1).bit_length(),2*(m+260)*1000+1)
print('TV, tail, mesh RMS upper',tv,tail,rounding)
print('projected RMS difference < 9/1000000')
