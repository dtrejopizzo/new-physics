from fractions import Fraction as F
n,b=20,7
c=F(14,15)
d=(1+c*F(13,16))/2
l=F(999,1000)
C=F(20,19)*(F(3,2)+F(2*b*b,(4*b-1)*n)+F(3,2)/(c*l)**2)
H=F(20,19)*((n-1)*d/c**2-n*l*l)+400*(1-l*l)
h=F(1,152)
lower=100000*(2-h)**2/(100000+303**2*h)
assert H<0 and C<F('3.587') and lower>F('3.94')
assert 1-C/lower>F('.089')
assert 1-2*F(19,20000)<l and l**250>=F(3,4)
print('C',C,'H',H,'individual lower',lower)
print('risk reduction > 0.089; pilot-only false pass >= 0.7125 at ideal power 0.95')
