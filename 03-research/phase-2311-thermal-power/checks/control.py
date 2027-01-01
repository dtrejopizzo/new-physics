from fractions import Fraction as F
count=0
for alpha in (F(1,12),F(1,5),F(1,4),F(2,5)):
    beta=min(F(1,10),alpha/2)
    for i in range(11):
        for j in range(11):
            p=i+j
            assert 2*p+min(i,j)+2*max(i,j)<=4*p
            for b in range(31):
                for logn in (20,40,60):
                    if 2*(5*p+b)<=logn:
                        assert 4*p+(1-alpha)*b-F(logn,2)<=-beta*logn
                    else:
                        assert -p-alpha*b<=-beta*logn
                    count+=1
print(count,'allocation inequalities across both thermal branches')
