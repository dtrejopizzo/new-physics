from fractions import Fraction as F
q=F(9702,10000)
def upper(p0,p1):
    # lower information from extreme cells for transverse and all cells for axial
    a=1-p1

    g=(1-p1)/(1-p1*F(95,100))
    v=F(35,100)+F(14,15)*2*g*(1-g)
    j=(p0*F(95,100))**2/F(35,100)
    y=a*a/v
    return 2/q**2*(2/(j+(1-F(105,100)*p1)**2/v)+1/(j+y+2*p0*F(95,100)*a/(F(35,100)+F(14,15))))
print('uniform upper millionths',int(max(upper(F(i,1000),F(i+1,1000)) for i in range(470,530))*10**6)+1)
p=F(53,100)
e=F(95,100)
f=p*e
g=(1-p)/(1-f)
for cos in (F(1),F(99,100)):
    a,b,c=0,0,0
    for x,t,prob in [(g,2*g*(1-g),(1-f)**2),(g/2,g,2*f*(1-f)),(0,0,f*f)]:
        v=F(35,100)+F(2,3)*F(65,100)*(1+cos)*t
        a+=prob/v
        b+=prob*x/v
        c+=prob*x*x/v
    robust=2/q**2*(2*(a-2*b+c)/(a*c-b*b)+1/a)
    oracle=2/q**2*(2/(a-2*(1+cos)*(b-c))+1/a)
    print(cos,int(robust*10**6),int(oracle*10**6)+1)
assert robust>F(8568,1000) and oracle<F(4845,1000)
assert all(upper(F(i,1000),F(i+1,1000))<F(5001,1000) for i in range(470,530))
