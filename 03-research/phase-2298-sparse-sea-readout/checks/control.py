from fractions import Fraction as F
from itertools import product
assert -F(1,4)+F(1,40)==-F(9,40)
assert -F(9,40)+F(1,5)==-F(1,40)
checks=0
for a in (13,20,40):
    N=4**a
    B=200
    for x in range(a+1):
        i=2**x
        for y in range(x,a+1):
            j=2**y
            if i**3*j**2>B*2**a:
                continue
            assert i**6*j**4<=B**2*N
            for d in (1,7,512):
                for flags in list(product((0,1),repeat=4))[1:]:
                    entries=1
                    for size,flag in zip((2*i,2*i,2*j,2*j),flags):
                        entries*=min(size,d) if flag else size
                    assert entries<=8*i*j*j*d
                    checks+=1
print(checks,'mixed dimensions and two exponent identities')
