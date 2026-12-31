from fractions import Fraction as F
g,h=F(21,100),F(224,1000)
assert h/g==F(16,15)
for i in range(101):
    e=F(i,100)
    d=e*(h-g)
    s=g+min(d,(h-g)/2)
    L,U=max(g,s-d),min(h,s+d)
    assert L==g and U==g+min(2*d,h-g)
    assert (1-L/U)**2/16==(min(2*e,1)/(15+min(2*e,1)))**2/16
    t=min(e,F(1,2))
    for a,b,c in ((L,g,h),(U,h,g)):
        common=(s-t*c)/(1-t)
        assert g<=common<=h and (1-t)*common+t*b==a
print("101 cue distances, endpoint mixtures and risk identities OK")
print("saturated HS squared floor", (1-g/h)**2/16)
