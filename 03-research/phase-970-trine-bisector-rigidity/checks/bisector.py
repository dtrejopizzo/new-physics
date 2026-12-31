from fractions import Fraction as F
D=F(1,12)
C=F(191,200)
S=F(29,100)
assert C*C<1-D and S*S>D and F(17,12)**2>2
assert C-S-2*F(17,12)*D/C>F(2,5)
assert 1/(4*(1-D))<1
assert F(1,2)*F(1,20)/(1-F(1,20))==F(1,38)
assert 2*C/38-D/38**2>F(1,20)
d=F(3,4)*F(7,25)**2
t=F(99,100)
old=(1-t*t)/d
improved=old*F(20,21)
upper=old*F(3,4)
assert 0<upper<improved<old<1
print("uniform pair penalty",F(1,5))
print("recursive correction",F(1,38))
print("bias",t,"h arguments, pair, improved, comparison",old,improved,upper)
