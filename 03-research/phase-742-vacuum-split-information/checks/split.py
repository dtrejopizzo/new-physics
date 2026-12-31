from fractions import Fraction as F
U=F('.016874')
a=F('.044')
P=F('.105')
K=F('1.02')
cap=F('.01577')
assert 1/(1-F('.09586'))-a<F('1.063')
assert 1/(1-F('.09586'))-2*a<K
assert 1/(1+F('.09583'))+2*a<K
assert (2*(U+a*P)*K+P*P*K*K/4)/(1-P)<F('.06')
assert cap*(1-2*P)-2*a*U-2*a*a*P>F('.0105')
def bins(n):
    for i in range(n):
        l=P*i/n
        h=P*(i+1)/n
        g=min(F('1.063'),U/l+a) if l else F('1.063')
        yield h,(g+K)**2/(1-P),max(0,cap-h*g*g/(1-h))
n=210
rows=list(bins(n))
small=0
bad=[]
for i,(p,x,r) in enumerate(rows):
    for j,(q,y,s) in enumerate(rows[:i+1]):
        C=p*q*(x+y-K*K+F('.06'))
        if C<=F('.0105'):
            small+=1
        elif C>r+s and (C-r-s)**2>4*r*s:
            bad.append((i,j))
print('bins, sea test, failures',n,small,len(bad),bad[:3])
assert not bad
assert cap/F('.999')<F('.01579')
