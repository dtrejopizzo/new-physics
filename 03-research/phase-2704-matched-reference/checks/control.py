from fractions import Fraction as F
b,w,k=map(F,(".1",".0032",".09"))
J=100000*F(".95")**2*F(".012")**2*b*b/(1-b)
assert J==4*F(".19")**2
lower=b*b*(1-J*J*F("1.19")**2/8)
V=F(455,50000)
L=F(".995")*F(".368")**2*b*b-F(".08")*w-w*w
S=((F(".04")+w)**2+V)**2/b**2
upper=b*b-2*k*L+k*k*S
assert F(".0094887879")<upper<F(".009903")<lower==F(".00996309048638")
print("matched upper",upper,"adaptive lower",lower)
