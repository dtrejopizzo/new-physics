from fractions import Fraction as F
from itertools import combinations
# In the u,w,a,b basis G complements occupations and swaps u,w.
def image(S):
    return {1-i if i<2 else i for i in set(range(4))-S}
pairs=[set(x) for x in combinations(range(4),2)]
kept=[S for S in pairs if (0 in S)==(0 in image(S))]
assert len(kept)==4 and all(len(S&{0,1})==1 for S in kept)
b,e,s=map(F,(".1",".003",".613"))
assert s<F(".92")*2/3 and 2*b/3+e<F(".07")
assert 2*e*2*b/3+e**2==F(".000409")
risk=(1-F(".34")*F(".995")*s*s)*b*b+F(".34")*F(".000409")+F(".17")**2*(F(".0091")+F(".07")**2)**2/b**2
print("retained",len(kept),"of",len(pairs),"risk upper",risk)
assert risk<F(".009435")<F(".0094887879")<F(".0097096")
