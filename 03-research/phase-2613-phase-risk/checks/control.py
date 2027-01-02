from fractions import Fraction as F
t=F(1,5)
u=t*t
l=1/(2-u)
a=(1+l)/2
x,y=l/a**2,l*l/a**2
C=a*((x+y)/2+u*(x-y)**2/(4*(1-u*(x+y)/2)))
H=(C+l)/2
assert H>l
print('l, C, H, relative risk saving',l,C,H,1-l/H)
assert F(2,5)*(1-F(1,16))/F(5,4)**3>F(1,15)
assert F(3,5)*(1-F(1,30))>F(16,31)
for nu2 in (F(0),F(1,2),l,F(3,5),F(9,10)):
    for i in range(11):
        for j in range(11-i):
            X,Y=F(i,10),F(j,10)
            D=1-X*X-Y*Y
            ans=0
            for z,w in [(X,Y),(Y,X)]:
                for s in (-1,1):
                    h=1+s*t*z
                    den=(1-nu2)*h**2+nu2*D*(1-u)
                    ans+=(nu2*D+w*w-(1-nu2)*nu2*D*(1-u)*w*w/den)/h/4
            assert ans<=max(l,nu2)
print('330 filter checks')
