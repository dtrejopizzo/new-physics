from fractions import Fraction as F
# Diagonal control: A=diag(a_i), B=diag(1/a_i).
a=[F(i,10) for i in [7,9,11,13]]
for x in a:
    row=[]
    for y in a:
        s=4/((x+y)*(1/x+1/y))
        assert s==1-((x-y)/(x+y))**2
        assert (s==1)==(x==y)
        row.append(str(s))
    print(*row)
