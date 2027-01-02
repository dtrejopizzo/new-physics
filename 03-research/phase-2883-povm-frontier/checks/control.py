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
k=1-2*t
c=F('.94')
rad=(1+k)*c/(1+k*c)
trans=(1-c)/(1-k*c)
assert min(rad,trans)>F('.968')
lo,hi=F('.9693'),F('.9694')
def balance(x):
 return x*x*(1-k)-(1-x)**2*(1+k)
assert balance(lo)<0<balance(hi)
z=V*p;x=U*(1-p)
b=a*z
e=1-a-s+b
T=a+s-2*b
err=eps*(U+V)
j=(a*V+err)**2/b+((1-a)*V-U+err)**2/(e-2*eps)
j+=2*((2*a*V-V+U)/2+err)**2/(T/2-3*eps)
assert (j-H)/G<F('.791')
z=V*q;x=U*(1-q)
b=a*z;e=1-a-w+b;T=a+w-2*b
m=min(a+x-b,(1-a)*z)
assert m>eps and e>2*eps
upper=w*(eps**2*(1/b+1/(e-2*eps))+(1/T+2*eps**2/m)/(1-eps/m))
assert upper<F('.268')
print('empty rational design',rad,trans)
print('empty optimum sum between',2*lo,2*hi)
print('filled upper ppm',int((j-H)/G*10**6)+1,int(upper*10**6)+1)
