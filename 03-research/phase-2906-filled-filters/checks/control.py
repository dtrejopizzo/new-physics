from fractions import Fraction as F
r=F(1,32)
assert 8*r< F(1,2)
assert 64*32*F(65,6)<23000
for H in (2,4,16,64):
 for eta in (F(1),F(4,5),F(1,10)):
  l=1-eta
  D=H*(1+l*H)
  assert 2/eta+8/(l+eta/H)<=18*(1+l*H)**(-1)*H/eta
  assert (1-eta+eta/H)*H**2<=D
  assert eta*H**2<=2*eta*D if eta<=F(1,2) else D<=2*eta*D
  q=eta*(1-F(1,2*H))
  fisher=(eta/(2*H))**2/(q*(1-q))
  print('H, efficiency, inverse Fisher at exact spin axis',H,eta,1/fisher)
