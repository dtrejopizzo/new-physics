from fractions import Fraction as F
for r in [F(1), F(13,12), F(9,8)]:
    w=F(1,3)+2*r/27
    t=2*r*w/(1+r*r*w)
    width=3*(r-1)**3/4
    print("r",r,"covered success",(1+t)/2,"root interval width <=",width)
    if r==1:
        assert (1+t)/2==F(15,19)
    if r==F(13,12):
        assert t>F(3,5) and width==F(1,2304)
r=F(13,12)
t=r/(1+r*r/2)
signed=(1+3*r*r/2)**2/(4*(1+r*r/2)**3)
assert t==F(312,457) and t>F(2,3)
q=(1-t)/2
gap=signed-t**3-4*q**3
assert gap>0 and gap**2>16*t**3*q**3
print("strict overestimate of squared frontier at bias",t,"signed square",signed)
