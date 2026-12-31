from fractions import Fraction as F
d=F('.95')
x,y,z=map(F,['.7982536','.7316516','.939889'])
X,Y,Z=map(F,['.798254','.731652','.939890'])
assert d>Z and d**3+2*x*y*z>d*(X*X+Y*Y+Z*Z)
b,c,m,R=map(F,['1.16','.94','.51','.11'])
assert X*X*(1+3*b*b)<4*c*c
mu=F('.03')
risk=(1+b)**2/(100000*m*c*c/2*(1+40*mu**2)+5*(1+b*b)/R**2)
print('lower in 1e-9 rad^2',risk*10**9//1)
assert risk>F('.000191200')
