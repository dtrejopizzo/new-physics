from fractions import Fraction as F
from itertools import product
patterns=range(16)
examples=[[1]*16,[9]+[0]*14+[7],[3,1,2,4]+[0]*12,[1]+[0]*6+[5]+[0]*8]
def records(weights,e):
    m=sum(weights)
    law=[[F(0) for j in patterns] for i in patterns]
    for i,f in product(patterns,repeat=2):
        k=bin(i).count('1')
        law[i][i|f]+=F(weights[f],m)*e**k*(1-e)**(4-k)
    return law,[sum(row[j] for row in law) for j in patterns]
n=0
for w,e in product(examples,(F(1,100),F(1,5),F(1,2))):
    law,p=records(w,e)
    _,u=records(w,e/2)
    assert sum(p)==1
    for i,j in product(range(1,16),patterns):
        if i|j!=j: continue
        q=sum(law[a][j] for a in patterns if a&i==i)
        assert q==e**bin(i).count('1')*sum(p[a] for a in patterns if a|i==j)
        assert q<=p[j]
        n+=1
print(n,'exact subset identities verified')
