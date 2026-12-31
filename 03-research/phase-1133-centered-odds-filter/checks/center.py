from fractions import Fraction as Q
p=Q(1,4)
for d in (4,8,32,128):
    t=1-p*(1+Q(1,d))
    rows=[]
    for s in (-1,1):
        h=1-p*(1+Q(3+s,4*d))
        c=Q(2+s,16*d)
        k=p*p*c*c/d
        det=sum(h*t-p*p*c*c*(j==0) for j in range(d))/d
        assert det==h*t-k
        assert det>0
        rows.append((h,k,det,p*h/d))
    avg=lambda j:(rows[1][j]+rows[0][j])/2
    sig=lambda j:(rows[1][j]-rows[0][j])/2
    z=sig(0)/avg(0)
    assert sig(3)-z*avg(3)==0
    residual=sig(2)-z*avg(2)
    assert residual==z*avg(1)-sig(1)!=0
    print(d,z,residual)
