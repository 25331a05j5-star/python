p=float(input("enter principal amount"))
t=float(input("enter time"))
r=float(input("enter rate"))
amount=p*(1+r/100)**t
ci=amount-p
print("compound interest =",ci)
