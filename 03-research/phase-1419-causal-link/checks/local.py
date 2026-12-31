from fractions import Fraction as F
M=[255,175,11,245,250,107,214,85,170,191,239,117,157,179,79,90,76,201,119,40,219,236,133,39,125,62,208,57,222,180,22,98]
assert len(set(M))==32
cost=[min(bin(i).count('1') for i in M if i&x==x) for x in range(256)]
z=F(27,25)
def kernel(t):
 b=(t*t-3*t/4+F(1,4))/4
 c=-t*(1-3*t/4+t*t/4)/4
 rows=[(F(1),F(0))]
 for j in range(8):
  rows=[(p/2+h*c*y,h*b*p-t**3*y/2) for h in (-1,1) for p,y in rows]
 return rows
# Columns of the weighted kernel, backwards through bit order
def tilt(t,d=F(0)):
 b=(t*t-3*t/4+F(1,4))/4
 c=-t*(1-3*t/4+t*t/4)/4
 w=[(z**i,d*z**i) for i in cost]
 for j in range(7,-1,-1):
  w=[((p+q)/2+b*(v-u),c*(q-p)-t**3*(u+v)/2) for (p,u),(q,v) in zip(w[:2**j],w[2**j:])]
 return w[0]
for t in [F(89,100),F(9,10),F(91,100)]:
 p,q=tilt(t)
 assert p==sum(w*z**i for (w,_),i in zip(kernel(t),cost))
 print(t,int(10**6*p),int(10**6*q),int(10**6*(z**16-(p+abs(q))**3)))
d=-F(1,200)
err=F(12,10000)*(z**8*(1-d)-(1+d))
upper=0
for j in range(100):
 p,q=tilt(F(8901+2*j,10000),d)
 upper=max(upper,*[(p+s*q+err)/(1+s*d) for s in (-1,1)])
U=-(-upper*10**7//1)*F(1,10**7)
assert U**3<z**16
# 12500 blocks, first overflowing count 66667
chunk=U**125/z**666
u=-(-chunk*10**9//1)*F(1,10**9)
prob=u**100/z**67/(1+d)
print('U',U,'overflow upper in 1e-30',-(-prob*10**30//1))
