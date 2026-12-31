from fractions import Fraction as F
for eta in (F(98,100),F(999,1000)):
 t=F(8,100)
 ratios=[]
 for i in range(100):
  x0=t*i/9900
  x1=t*(i+1)/9900
  D=eta-t-x0
  d=eta-t-x1
  # split spectator h into ten bins
  for j in range(10):
   h=x0*j/10
   H=x1*(j+1)/10
   k=t*d
   K=t*D
   b=k/2+h*(t+d+h)
   B=K/2+H*(t+D+H)
   c=1-t-D-2*H+b
   C=1-t-d-2*h+B
   p=1-B-C
   P=1-b-c
   assert min(b,c,p-D)>0
   f=K*K*(1/b+1/c)/4+(t+K)**2/(2*(p+d))+(t-k)**2/(2*(p-D))
   u=t*t/p
   v=t**4*(1/(p*p+d*d)+1/(p*p-D*D))/2
   sep=max(f*f+2*f*u+v,2*f*u+2*v,4*v)/2
   bell=(k*k*(1/(4*B)+1/(4*C)+1/P))**2
   ratios.append((bell/sep,bell,sep))
 print(eta,min(r[0] for r in ratios)*10000//1,min(r[1] for r in ratios)*10**7//1,max(r[2] for r in ratios)*10**7//1+1)
 assert all(r[0]>(F(114,100) if eta==F(98,100) else F(125,100)) for r in ratios)
 if eta==F(98,100):
  assert all(r[1]>F(4088,10**6) and r[2]<F(3626,10**6) for r in ratios)
