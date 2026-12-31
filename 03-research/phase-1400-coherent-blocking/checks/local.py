from fractions import Fraction as F
from itertools import product
for r in [F(-9,10),F(-1,3),F(0),F(1,2)]:
    law={}
    for s in product((-1,1),repeat=8):
        mass=F(1,2)
        dr=0
        for a,b in zip(s,s[1:]):
            mass*=(1+r*a*b)/2
            dr+=a*b/(1+r*a*b)
        choices=[]
        for a,b in zip(s[::2],s[1::2]):
            choices.append('DF' if a!=b else ('V' if a<0 else 'F'))
        mass/=2**sum(len(c)==2 for c in choices)
        for w in product(*choices):
            score=[0,0,dr]
            for i,k in enumerate([0,1,1,0]):
                if len(choices[i])==2:
                    score[k]+=s[2*i]*(1 if w[i]=='F' else -1)
            row=law.setdefault(w,[0]*4)
            for i,z in enumerate([1]+score):
                row[i]+=mass*z
    assert len(law)==81 and sum(a[0] for a in law.values())==1
    for w,(p,x,y,d) in law.items():
        assert law[w[::-1]]==[p,-x,-y,d]
    J=[[sum(a[i]*a[j]/a[0] for a in law.values()) for j in range(1,4)] for i in range(1,4)]
    assert J[0][2]==J[1][2]==0 and J[2][2]>0
    q,p=(1+r)/4,(1-r)/4
    b=q*p*r*r*(1+1/(2+r))
    x,y=J[0][0]-b,J[1][1]-2*b
    assert min(x,y)>=0 and x*y>=J[0][1]**2
    assert sum(a[2] for w,a in law.items() if w[1:3]==('V','D'))==q*p*r
    print(r,'81 words, reversal, VD slope and Fisher bound OK')
