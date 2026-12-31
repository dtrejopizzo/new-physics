from fractions import Fraction as F
# Units 0,1,2,3: vacuum, first, second, pair.
def survives(a,b,extra):
    out={}
    for swap in (0,1):
        for sign in (0,1):
            for phase in range(1+extra):
                perm=[0,1+swap,2-swap,3]
                power=[0,phase,phase+2*sign,2*(phase+sign+swap)]
                j=(power[a]-power[b]+2*(swap+sign))%4
                key=(perm[a],perm[b],j%2)
                out[key]=out.get(key,0)+(1 if j<2 else -1)
    return {k:F(v,4*(1+extra)) for k,v in out.items() if v}
for extra in [0,1]:
    for a in range(4):
        for b in range(4):
            if (a in (1,2))!=(b in (1,2)): continue
            A=survives(a,b,extra)
            B={}
            if {a,b}=={1,2}:
                B={(a,b,0):F(1,2),(b,a,0):F(-1,2)}
            if {a,b}=={0,3} and not extra:B={(a,b,0):1}
            assert A==B
    print('all 8 parity-preserving matrix units passed',4*(1+extra))
assert 94000*22+15*60*21<=2100000
assert 86000%8==8000%8==0
# Contrast and second-moment degradation allowed by the 746 floor.
gap=F(1680)*F('.98')**2/F('1.02')
print('information per gain floor with degradation',gap)
assert gap>1579
