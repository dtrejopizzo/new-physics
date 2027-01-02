from fractions import Fraction as F
cyc=[(2,3,4),(3,4,2),(4,2,3)]
def route(pair):
    for i,j,k in cyc:
        if j in pair:
            pair=tuple({k:6,6:k}.get(x,x) for x in pair)
    return pair
for i,j,k in cyc:
    assert route((1,i))==(1,i) and route((j,k))==(j,6)
t,b,h,E,V,y=map(F,(".912",".1",".012",".004",".00939",".616"))
g=F(5,7)
assert g*(F(".92")-F("1.92")*F(".03"))==y
B=t*(1-t)/2
H=g*(t*t+B+F(".08"))+8*(t+F(".12"))/42+F(".081")
assert 4*(h*H+F(".0002"))/(50000*(t*t*h)**2)<V
assert -F(".8")*F(".995")*b*b*y+F(".8")*b*E+16*b*(g*b+E)*((g*b+E)**2+V)<0
risk=b*b-F(".4")*(F(".995")*y*y*b*b-2*y*b*E-E**2)+4*((y*b+E)**2+V)**2
assert risk<F(".00945")<F(".0094887879")
for f in (F(28),F("15.3")):
    D=5/(2*f)
    print("GHz",f,"minimum ns",D,"inverse rate ns",D/F(".06"))
print("risk upper",risk)
