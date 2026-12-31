from fractions import Fraction as Q
c=Q(1,2)
for x,y in [(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13))]:
    axes=[(x,y),(-y,x),(-x,-y),(y,-x)]
    for i in range(2):
        assert sum(v[i] for v in axes)==0
        for j in range(2):
            assert sum(v[i]*v[j] for v in axes)/4==Q(int(i==j),2)
for uniform in (True,False):
    def moment(k):
        return Q(1,k+1) if uniform else Q(1)
    petz=c*(1-moment(2)/2)
    best=c*(1-moment(1)/2)
    assert (petz,best)==((Q(5,12),Q(3,8)) if uniform else (Q(1,4),Q(1,4)))
    print('uniform' if uniform else 'sharp','Fisher diagonal',c*c*moment(2)/2,'Petz',petz,'optimal',best)
