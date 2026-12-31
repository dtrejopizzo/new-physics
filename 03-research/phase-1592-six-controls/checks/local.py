from fractions import Fraction as Q
# Coordinates of differences in A,B. Trine uses sine in units of sqrt(3).
cs=[1,Q(-1,2),Q(-1,2)]
ss=[0,Q(1,2),Q(-1,2)]
n=0
for i in range(-20,21):
 for j in range(-20,21):
    if i*i+j*j>400:continue
    x,y=Q(i,20),Q(j,20)
    for p,q,h in [(x,-y,1),(y,x,0)]:
        real=[h-2*c*p for c in cs]
        imag=[-2*s*q for s in ss]
        assert sum(real)==3*h and sum(imag)==0
        assert sum(c*r for c,r in zip(cs,real))==-3*p
        assert sum(c*t for c,t in zip(cs,imag))==0
        assert sum(s*r for s,r in zip(ss,real))==0
        assert sum(s*t for s,t in zip(ss,imag))==-q
        assert h*(x*x+y*y)-p*x+q*y==0
    n+=1
print('disk points',n,'source settings',6,'ordered cells',36)
