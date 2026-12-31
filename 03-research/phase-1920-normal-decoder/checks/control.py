from fractions import Fraction as Q
c=Q(1,2)
for a in (Q(1,5),Q(1,2),Q(3,4),Q(99,100),Q(1)):
    gamma=1-a
    G=c*c*a*a
    t=gamma*G/2
    P=c*(1-a*a)
    opt=c*(1-a)
    bloch=a+t*P/(a*c)
    corrected=c*(1-a*bloch)
    assert a<=bloch<=1 and corrected==(1-t)*P
    assert opt<=corrected<=P
    assert (corrected<P)==(a<1)
    assert max(P,c)==max(corrected,c)==c
    print(a,'Petz',P,'corrected',corrected,'best',opt,'disk',c)
