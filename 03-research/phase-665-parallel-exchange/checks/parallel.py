from fractions import Fraction as F
from itertools import product
p=F('.95')
g=F('.328')
assert p*p*F('.999')**2*F('.90')**2*F('.45')>g
B=15*p*p*F('2.4')+3*(1+p**4*F('2.4')**2)+6*p**4*F('2.4')*F('.55')
risk=B/(4*g*g*833)
print('risk <=',risk)
assert risk<F('.157')
for x,a,l,v in product((-1,F(1,3),1),(F('.45'),F('.55')),(F('.99'),1),(F('.97'),1)):
    law={(j,k):F(1,4)*(1+k*v*(a*x+(1-a)*l*j)) for j,k in product((-1,1),repeat=2)}
    assert min(law.values())>=0 and sum(law.values())==1
    mean=sum(k*q for (j,k),q in law.items())
    pair=sum(j*k*q for (j,k),q in law.items())
    assert l*mean==x*(l*v-pair)
print('24 ideal records OK')
