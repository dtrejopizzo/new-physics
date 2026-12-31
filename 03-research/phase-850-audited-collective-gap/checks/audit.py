from fractions import Fraction as F
def accept(p):
    return (1-p)**959*(1+959*p)
n,b,N,M=8,5,100000,92320
p=F(19,3840)
l=1-F(2*(n-1),n)*p
L=(1+l)/2
c=F(10,11)
d=(1+c*F(9,12))/2
C=F(N,M)*(F(3,2)+F(2*b*b,(4*b-1)*n)+(1+d/2)/(c*c*L*L))
H=(7*d/(c*c)-8*l*l)/(L*L)
bracket=F(N,M)*(H-1)/2+N*(1-L)**2/(2*L*L)
assert bracket<0 and C<F('3.86')
assert 960*n+M==N and 5770*2*n==M
assert accept(p)<F(1,20) and accept(F(1,3500))>F(96,100)
assert 1-F(7,4)*F(1,3500)==F('.9995')
h=F(1,152)
lower=N*(2-h)**2/(N+303**2*h)
assert lower>F('3.94') and 1-C/lower>F(2,100)
assert 2*(1+F(b,n))**2+2/(c*L)**2<16
assert 1-(1-F(3,4)/L)/2-F(4,100)>F(4,5)
print('gain floor',l,'upper',C,'conservative bracket',bracket)
for a in (p,F(1,3500)):
    k=int(accept(a)*10**6)
    print('pass at',a,'between',k,'and',k+1,'millionths')
