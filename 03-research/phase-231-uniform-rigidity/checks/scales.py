from fractions import Fraction as F
def tiny(j):
    return F(1,10**j)
t,G,r=tiny(1498),tiny(650),tiny(60)
assert 4*t/G<tiny(300)
assert 30*tiny(325)+4*G<tiny(300)
assert 2*(4*tiny(3000)+tiny(298))<tiny(148)**2
assert 2*tiny(147)<tiny(120)/2
assert 4*r+9*t<tiny(25)**2
assert F(4,499999)+2*t<tiny(4)
assert (10**14+4)*r/2<tiny(44)
assert 2*(2*10**7+1)*tiny(44)<tiny(34)
assert 4*3*tiny(44)*(2*10**7+1)+2*10**7*t<tiny(32)
assert 2*(tiny(32)+3*tiny(16))/tiny(5)<tiny(9)
assert 2*F(1,100)+F(1,20)<F(1,2)
print('rigidity scale inequalities OK')
