from fractions import Fraction as F
grid=[F(i,4) for i in range(5)]
n=0
for m in grid[1:-1]:
    h=m*m
    J=1/h+2/(m-h)+1/(1-2*m+h)
    for x in grid:
        for y in grid:
            R=(1-x)*(1-y)
            a=x*(1-m)+y*m
            b=y*(1-m)+x*m
            assert a*b-x*y==m*(1-m)*(x-y)**2
            for p in grid:
                D=R*h+m*(x*(1-y)*p+y*(1-x)*(1-p))
                C=x*p+(1-x)*m-D
                B=y*(1-p)+(1-y)*m-D
                assert C==R*(m-h)+a*p and B==R*(m-h)+b*(1-p)
                assert 1-D-C-B==R*(1-2*m+h)+(1-m)*((1-x)*y*p+(1-y)*x*(1-p))
                n+=1
    print('mean',m,'adaptive phase',1-m,'bath',(1/h+1/(m-h))/J)
print('plane and population cases',n)
