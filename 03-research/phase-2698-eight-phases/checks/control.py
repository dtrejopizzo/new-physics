from fractions import Fraction as F
cyc=[(2,3,4),(3,4,2),(4,2,3)]
def route(pair):
    for control,a,b in [(i,1,5) for i,j,k in cyc]+[(j,k,6) for i,j,k in cyc]:
        if control in pair:
            pair=tuple({a:b,b:a}.get(x,x) for x in pair)
    return pair
for i,j,k in cyc:
    assert route((1,i))==(5,i) and route((j,k))==(j,6)
t,h,b,V=map(F,(".95",".012",".1",".0083"))
assert 2*F(".000321")**2<(F(".00051")*t*t)**2
assert 4*(h*(t*t+F(".080121"))+F(".0002"))/(50000*(t*t*h)**2)<V
assert b*(1-F(".92")**2+2*F(".051")+F(".051")**2)<F(".026")
risk=F(".0778")**2+F(".09")*(2*F(".101")**2*V+V**2)/b**2
print("routing OK, risk upper",risk)
assert risk<F(".0083")<F(".008556")
