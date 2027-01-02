from fractions import Fraction as F
U,V,a,t=map(F,('.005','.19','.79','.001'))
R=3000
tail=F(300,54*R**3)
eps=F(1,10**9)
assert tail/(1-tail)<eps
assert U+V<F('.2') and max(U+a,V)/(1-tail)<F('.8')
def point(z):
 p=z*U/(V*(1-z)+U*z)
 s=U*(1-p)+V*p
 assert V*p==s*z
 return p,s
p,s=point(t)
q,w=point(1-t)
H=(V-U)**2/(s*(1-s))
G=U*V/(s*p*(1-p))
rad=((a*V-eps*(U+V))**2/(a*V*p+eps)-H)/G
trans=w/(a+w-2*a*w*(1-t)+2*eps)
for name,z in [('p',p),('q',q),('radial',rad),('transverse',trans),('sum',rad+trans)]:
 print(name,z,'floor ppm',int(z*10**6))
assert rad>F('.788') and trans>F('.267') and rad+trans>F('1.055')
