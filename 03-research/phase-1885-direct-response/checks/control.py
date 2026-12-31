from fractions import Fraction as Q
# Upper bounds sqrt(6)<5/2, 1/sqrt(6)<1/2, sqrt(15)<4.
assert 6<Q(5,2)**2 and 6>4 and 15<16
r=Q(1,2)
h=Q(1,3)
k=Q(3,5)
z=Q(9,10)
b=Q(2,5)
D1=(5/h + k*k*5/(2*h*h))/(z*z)
D2=(1+Q(8,5))*D1
D3=(D2+4+1)/b
J=Q(73,50)
assert J*J>Q(17,8)
floor=(3-J)/2
penalty=D2+2*D3
assert floor==Q(77,100)
print("liminf normalized loss >",floor/5)
print("finite normalized loss >", (floor-penalty/10000)/5, "if gap <= 1/100000000")
assert (floor-penalty/10000)/5>Q(14,100)
old=(Q(6,7)/(4*Q(527,14)*256*5**63))**2
assert floor/old>10**96
print("improvement of limiting lower bound > 10^96")
