from fractions import Fraction as Q
from itertools import product
assert 4*(Q(160,159)**2-1)<1-Q(419,517)-Q(1,10)
assert Q(4095,4096**2)<Q(63,64**2)<Q(1,64)<Q(31,32**2)
assert 3**5<2**8 and 4096**100<2*4095**100
assert (5+Q(3,400)-Q(4,5))*Q(5,4)<Q(527,100)
count=0
for n in range(1,4):
    weights=[3**(n-bin(x).count("1")) for x in range(2**n)]
    M=4**n
    for cells in product(range(2),repeat=2**n):
        masses=[sum(w for w,i in zip(weights,cells) if i==j) for j in range(2)]
        cuts=sum(w*sum(cells[x]!=cells[x^(1<<j)] for j in range(n))
                 for x,w in enumerate(weights))
        # 4 M H(L) <= 4 cuts h(1/4)
        assert M**(4*M)*3**(3*cuts)<=2**(8*cuts)*masses[0]**(4*masses[0])*masses[1]**(4*masses[1])
        count+=1
print(count,"biased binary partitions passed; series and threshold margins passed")
