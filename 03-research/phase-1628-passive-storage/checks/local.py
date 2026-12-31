from fractions import Fraction as F
from itertools import product
words=list(product((0,1),repeat=4))
def cell(y):
    return tuple(sorted((y[0]+y[3],y[1]+y[2])))
assert len(set(map(cell,words)))==6
for y in words:
    for i in range(4):
        assert cell(y)!=cell(y[:i]+(1-y[i],)+y[i+1:])
# Eight balanced splitters. A gives the identity permutation and B an 8-cycle.
ok=[]
for bits in product((0,1),repeat=8):
    if len({(i+v)%8 for i,v in enumerate(bits)})==8:
        ok.append(bits)
assert ok==[(0,)*8,(1,)*8]
print("directed neighbors",64,"cycle inputs",ok)
# m(r)=Ar+Br^3, extraction via m(1/2), m(1)
assert F(8,3)*F(1,2)-F(1,3)==1 and F(8,3)*F(1,8)-F(1,3)==0
for t in (F(11,100),F(9,10),F(95,100),F(98,100)):
    for k in (8,108):
        lower=t**8/(18*k*k*128*6*32)-F(2,10**13)
        print(t,k,"floor x1e15",int(lower*10**15//1))
