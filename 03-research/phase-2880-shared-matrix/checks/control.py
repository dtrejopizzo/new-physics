from fractions import Fraction as R
a=R(4,5)
n=0
for i in range(1,11):
 s=R(i,100);r=1-s
 assert a/(a+s)+(1-a)/(1-a-s)==(2*a*(1-a)+(1-2*a)*s)/((a+s)*(1-a-s))
 for j in range(1,10):
  z=s*j/10;x=s-z;b=a*z;e=r-a*(1-z);T=1-b-e
  for d in (-s,s/3,0):
   for v in (-z,z/2,z):
    p=a*v;q=p-d;l=v-z*d/s
    Q=p*p/b+q*q/e
    assert T*Q+(p+q)**2==Q-(e*p-b*q)**2/(b*e)
    assert Q-T*d*d/(s*r)==a*s*(1-2*z)*l*l/(z*x)-a*(1-2*s-a*(1-2*z))*x*(d-s*r*l/x)**2/(s*s*e*r)
    n+=1
print('sector and cancellation pairs',n)
