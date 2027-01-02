from fractions import Fraction as F
t,h,b,w,k=map(F,(".912",".012",".1",".0032",".57"))
assert 4*(h*(t*t+F(".0811"))+F(".0002"))/(t*t*h)**2<=455
assert F(455,20000)<=F(".02275") and F(455,80000)<=F(".00569")
for a,u in [(b,w),(F(".5"),F(".0085"))]:
    assert 2*(F(".0092")*a+F(".0011")/t**2)**2<u*u
    L=F(".995")*F(".368")**2*b*b-b/a*(F(".4")*(a*w+b*u)+u*w)
    S=((F(".4")*a+u)**2+F(".02275"))*((F(".4")*b+w)**2+F(".00569"))/a**2
    if a==b:
        assert b*b-L*L/S>F(".0099")
    else:
        risk=b*b-2*k*L+k*k*S
        print("strong pilot upper",risk)
        assert risk==F(".009343835590156264")<F(".009344")<F(".0094887879")
