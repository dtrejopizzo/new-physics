from fractions import Fraction as F
x=[F(i,40) for i in (16,19,25,28)]
a=[F(i,81) for i in (3325,-5600,4256,-1900)]
assert [sum(w*t**k for w,t in zip(a,x)) for k in range(4)]==[1,0,0,0]
assert 1/(2*sum(map(abs,a)))==F(27,10054)
e=F(1,10**7)
assert (18*e+25*e*e)/(F(2,5)-4*e)<F(1,1000)
assert 2*16==32 and 4*8==32
print('moments 1 0 0 0 | harmonic 27/10054 | slope and recursion constants OK')
