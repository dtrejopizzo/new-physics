from itertools import combinations
def evolve(x,mask,tag,order):
    sign=1
    for j in order:
        if j==3:
            if tag:
                if x&5==5:
                    sign=-sign
                x=((x&1)<<2)|(x&2)|((x&4)>>2)
        elif x&mask&(1<<j):
            sign=-sign
    return x,sign
def trace(a,b,tag,order):
    terms=[]
    for x in range(8):
        y,s=evolve(x,a,tag,order)
        u,t=evolve(x,b,tag,order)
        terms.append(s*t*(y==u))
    return sum(terms)
n=0
for order in [(0,1,3,2),(0,1,2,3),(0,1,2)]:
    for i,j in combinations(range(3),2):
        a,b=1<<i,1<<j
        assert trace(a,b,False,order)==0
        for spectator in ['A-tag','A-other','B','C-tag','C-other']:
            extra=(1<<(3-i-j)) if spectator=='C-tag' else 0
            tag=spectator=='A-tag' and (i,j)==(0,2)
            assert trace(a|extra,b|extra,tag,order)==8*int(tag and order==(0,1,3,2))
            n+=1
print('Parity histories',n,'plus 9 empty spectator controls OK')
