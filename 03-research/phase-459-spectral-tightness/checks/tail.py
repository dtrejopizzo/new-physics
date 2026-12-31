from fractions import Fraction as F
# Mass on the dyadic annulus is at most four times the weighted tail.
for n in range(1,65):
    for k in range(n,2*n+1):
        assert F(1,4)<=F(n,k)**2<=1
# B=1-t^2 on [-1,1]. c=B'+BG, G=-B^2/2.
# |c|<=2.5, |c'|<=7, |(c Phi)'|<=8.25.
# variation <= 2*8.25+2*2.5=21.5 per section, including both jumps.
p=F(314,100)
V=F(43,2)
Z2=2*V**2/(4*p*p)
U2=V**2/(4*p*p)
assert Z2<25
# X<=1, Y<=2, L<=4, M<=9. Use sqrt(2)<3/2.
err=(2+2*(4+2*9)/p+Z2+2*F(3,2)*5+U2)/(4*p*p)
print('upper absolute remainder constant in millionths',-(-err*10**6//1))
C=F(2,9)/F(22,7)**4
nu=10000
assert err/nu<C/10
print('relative error below one tenth from',nu)
