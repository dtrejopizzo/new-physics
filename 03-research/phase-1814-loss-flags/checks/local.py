from fractions import Fraction as F
from itertools import product
eta=F(4,5)
for m in range(2,9):
    info=F()
    mass=F()
    for word in product(range(2), repeat=m):
        n=sum(word)
        p=(eta/2)**n*(1-eta/2)**(m-n)
        dp=(-1)**(m-n)*(eta/2)**m
        mass+=p
        info+=dp**2/p
    assert mass==1 and info==(eta/(2-eta))**m
    full=eta**m
    gap=full/50
    assert full-info>=gap
    print(m,'minimal',info,'full',full,'one omitted gap >=',gap)
