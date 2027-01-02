from fractions import Fraction as F
g=F(1,2000)
a=F(22,7)/200
b=F(347,100)
assert 12<b*b and 62*a<F(99,100)
assert 62*a<F(975,1000) and g/2/a>F(15,1000) and a*a*2/g<1
assert (62+100*b/40)*100<72*99
assert 160000<11000*15 and 72+160<235
assert F(180017,100000)**2+a<F(183,100)**2
assert 100/g+50*b*b+62*b<201000
assert F(122,100)**2*41000+41*5000<270000
assert b+220<224
assert 11000+(270000+200*11000+210000*b)*F(1000,15)/50<4400000
w=F(1831,1000)
err=F(235,10**6)
assert F(183,100)+err<w
assert 213*(err+w/20000+F(17,100000))<F(11,100)
assert 213*w/50000<F(1,100)
assert 106*g*F(100007,100000)*err<F(26,10**6)
assert 106*10<169*2*F(314,100)
print('peak GHz <169 | command <=224 | slew <=4400000 | e,d,exterior pass')
