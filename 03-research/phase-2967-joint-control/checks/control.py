from fractions import Fraction as F
P,S=F(5),F(20)
assert P**2>17 and S**2/12>17
I=P**2*(1-4*P/(3*S))
assert I==F(50,3)<17
print('separate action ceilings',P**2,S**2/12,'joint',I)
# Chord between two orthogonal directions on a plateau
assert 2*P**2>(S*F(1,4))**2
assert 2*F(22,7)<7
def error(m,P,S,O,W):
 h=F(1,m)
 assert h*P**2<=2 and h*O<=1
 L=S+(O+O**3*h*h)*P
 A=P**2/2
 delta=h*(L+P*(A+P*L+A*A/2))
 return (2*P*W*delta+P**2*(4*W**2+1)*h+2*O**3*h*h)
for m in [10**7,10**8,10**9]:
 E=error(m,P,S,F(7),F(6))
 print('illustrative mesh',m,'inflation ceiling ppm',int(E*10**6)+1)
assert E<F('.001')
