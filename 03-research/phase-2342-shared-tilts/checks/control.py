from fractions import Fraction as F
assert F(1031,1000)**2>F(17,16)
assert F(3,8)*F(4,5)*F(999,1000)**11*(F(957,1000)-F(29,400))/F(1031,1000)>F(24,100)
gap=F(3,8)*(F(4,5)*F(999,1000)**11*(F(957,1000)*(1-F(22,112)**2/2)-F(29,400))/F(1031,1000)-F(5,24))-F(16,10**24)
assert gap>F(17,100) and F(12,100)-F(7,96)>F(47,1000)
assert 14**4<=40000<15**4 and divmod(40000,52)==(769,12)
print("target floor",float(gap),"allocation 769 or 770")
for x in (1,2j,3-4j):
    for c in (1,1j,-1,-1j):
        for y in (1+2j,2-1j,0):
            u=(1,1j,-1,-1j)
            f=[((1+(z*x).conjugate())*(c+z*y)).imag for z in u]
            assert sum(f)==4*(c+x.conjugate()*y).imag
            assert 1j*sum(z.conjugate()*v for z,v in zip(u,f))==2*(y-x*c.conjugate())
print("36 Gaussian integer identities")
