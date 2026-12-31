from fractions import Fraction as F
from itertools import product
from collections import defaultdict
groups = defaultdict(list)
for a,b,c,d,u,v in product(range(2),repeat=6):
    z=a-b
    h=d+v-c-u
    w=F(4**(2-h),2500)
    groups[a+b+c+d+u+v,h-z].append((w,z))
assert sum(w for g in groups.values() for w,z in g)==1
top=sum(sum(w*z for w,z in zip(sorted(w for w,z in g),sorted(z for w,z in g))) for g in groups.values())
p=F(4,5)
pulse=2*p-1+p*(1-p)*(2*p-1)/2
assert top>=pulse>F(3,5)
print('pulse',pulse,'face',top)
