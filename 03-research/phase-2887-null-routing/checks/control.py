from fractions import Fraction as F
U,V,a,eps,t=map(F,['.005','.19','.79','.000000001','.195'])
dlo,dhi=F('.03082'),F('.03083')
assert dlo**2<U*V<dhi**2
delta=F('.001')
m=(eps+delta)/(1-t)
r=t-a*V+2*delta+2*m
bound=2*delta+r/2+t*(r+4*delta)/(2*(2-t))
assert bound<dlo
print('fixed transverse upper ppm',int(bound*10**6)+1)
for mass,flow,extra in [(1-a-U,U*-1+(1-a)*V,0),((a+U)/2,a*V-(V-U)/2,dhi/2)]:
 assert flow-6*eps>F('.03')
 assert flow+7*eps+extra<t*(mass-3*eps)
 print('random slack lower ppm',int((t*(mass-3*eps)-flow-7*eps-extra)*10**6))
assert U*V*eps<a*F('.03')/3
assert t/(1-F(300,54*3000**3))<F('.795')
