from fractions import Fraction as F
from math import factorial
def bounds(x):
    s=sum(x**k/factorial(k) for k in range(100))
    return s,s+x**100/factorial(100)/(1-x/101)
def up(x):
    return bounds(F(x))[1]
def tail(x):
    return 1/bounds(F(x))[0]
eps=F(1,10**14)
fail=tail(39)*(1+(up('5.4')-1)/F('.6')+up('5.4'))+tail(34)
assert fail<eps and 1/(1+up(32))>eps
assert up('.693')<2<bounds(F('.694'))[0]
heat=F('.694')+F('.4')+F('1.6')*(tail(9)+tail('3.6')/F('.6'))
assert heat<F('1.17')
assert up('29.9')<10**13 and tail(33)<eps
assert F('.693')-34*eps+F('.64')/(39-F('.693')-F('29.9'))>F('.768')
T=28802
end=T+4+2049*23
assert end==75933 and end+2048==77981 and end-T+42==47173
assert 20*end<3*700000 and F(end**2,4*700000**2)<F('.01')
a=2*tail(55)
v=a*(6*2049*39+2*(3*T+F(22,7)))
assert 4098*(F('1.17')+39*34*(2*v+a))<4795
assert F('.019824')+60000*(v+4098*eps)<F('.020')
print('edge failure upper in 1e-17 units',-(-fail*10**17//1))
print('edge heat upper thousandths',-(-heat*1000//1),'clock',end+2048)
