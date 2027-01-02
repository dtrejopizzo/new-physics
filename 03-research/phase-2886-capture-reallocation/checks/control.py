from math import isqrt
from fractions import Fraction as F
U,V,a,e,u,v,l=map(F,['.005','.19','.79','1e-9','.01','.024','.161'])
assert u+v+l==U+V
tail=F(300,54*3000**3)
assert (u+v+l)/(1-tail)<a+U
assert 4*u*v>U*V
for x in [4*u*v,U*V]:
 n=isqrt(int(x*10**12))
 print('TV floor ppm',n)
r=(1-v-l)/(1-u)
zero=[F(0),1-a-U,(a+U)/2,(a+U)/2]
one=[a*V,(1-a)*(1-V),(a+V-2*a*V)/2,(a+V-2*a*V)/2]
assert sum(zero)==sum(one)==1
for i,c in enumerate([0,0,F(1,2),F(1,2)]):
 if i:assert zero[i]-3*e>u*c
 margin=one[i]-3*e-v*c-r*(zero[i]+3*e-u*c)
 assert margin>F('.001')
 print('residual lower ppm',int(margin*10**6))
for p in [F('.008'),F('.004')]:
 print('risk ceiling billionths',int(p/(90000*l)*10**9)+1)
assert F('.008')/(90000*l)<F(553,10**9)
assert F('.004')/(90000*l)<F(277,10**9)
