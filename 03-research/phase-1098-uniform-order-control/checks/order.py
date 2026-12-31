from fractions import Fraction as Q
for p in (2,4,8,16,32,64):
    widths=[1-Q(r-1,2*p) for r in range(1,p+1)]
    assert min(widths)>Q(1,2)
    for m in range(2,13):
        k=2**m-1
        edges=(k+1)*m
        children=k*edges+2*(k+1)+1
        assert children<=2*(k+1)**3
        assert (p+1)**3 >= p*p+p
    print(p,widths[-1],p*(p+3),children)
