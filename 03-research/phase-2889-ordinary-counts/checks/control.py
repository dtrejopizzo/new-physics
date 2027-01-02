from fractions import Fraction as F
U,V,a,e,t=map(F,['.005','.19','.79','.000000001','.195'])
err=16*e
assert e*(1+3/F('.207'))<err
for h in map(F,['.207','.2073']):
 x=1-F('.205')/h
 z=F('.8499')-F('.1701')/h
 assert min(x,z)>err
 lo=(x-err)*(z-err)-(F('.03083')+F('.000013'))**2/(2-h)**2
 hi=(x+err)*(z+err)-F('.03082')**2/(2-h)**2
 if h==F('.207'):assert hi<0
 else:assert lo>0
 print('root bracket signs',h,lo>0,hi<0)
assert F('.03082')**2<U*V<F('.03083')**2
assert (a*V+e)*e<F('.000013')**2
assert 2-(F('.3751')-6*e)/F('.2073')<t
u,v=F('.055'),F('.14')
assert u+v==t
assert F('.1756')**2<U*V/(4*u*v)<F('.1757')**2
assert 2*(e+U*V*e/a)/t<11*e
for g in [F('.1756'),F('.1757')]:
 for x,z,i,j in [(0,a*V,0,0),(1-a-U,(1-a)*(1-V),0,0),(F('.3975'),F('.3399'),1,0),(F('.3975'),F('.3399'),0,1)]:
  n=x-g*((1-u)*i+u*j)
  c=n+(z-x-g*(v-u)*(j-i))/t
  if x:assert n>F('.2')
  assert c>F('.012')
  assert 14*e*(1+2/t)<F('.000001')
print('single counter margins OK')
