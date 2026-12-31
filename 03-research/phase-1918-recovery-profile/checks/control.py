from fractions import Fraction as Q
c,z=Q(3,5),Q(3,4)
x,h=Q(12,13),Q(5,13)
assert x*x+h*h==1 and z*z+c*c<=1
top2=h*h+(c*x/2)**2
margin=c*x+z*h-2*Q(9,50)
assert margin>0 and margin**2>top2
y,w=Q(3,5),Q(4,5)
assert y*y+w*w==1
upper2=((z-y)**2+c*c*(1-w/2)**2)/4
assert upper2==Q(39,200)**2
print('centered',c/4,'displaced strictly above',Q(9,50),'at most',Q(39,200))
