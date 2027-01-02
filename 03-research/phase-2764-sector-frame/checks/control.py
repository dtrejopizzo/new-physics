from fractions import Fraction as F
v,e=F(1,64),F(1,10**9)
assert v-48*e>F(15624,10**6)
assert v-16*e>F(15624,10**6)
h=F(3,20)
a,b,c,d=[(1,x,y) for x in (-h,h) for y in (-h,h)]
assert tuple(-i+j+k for i,j,k in zip(a,b,c))==d
p=[F(1,8),F(3,8),F(1,2)]
dp=[F(1,4),F(-1,8),F(-1,8)]
s=[y/x for x,y in zip(p,dp)]
w=sum(p[:2])
dw=sum(dp[:2])
within=sum(p[i]*(s[i]-dw/w)**2 for i in range(2))
total=sum(x*y*y for x,y in zip(p,s))
assert total==within+dw**2/(w*(1-w)) and within>0
print('matrix floor',v-48*e,'sector floor',v-16*e,'within',within,'total',total)
