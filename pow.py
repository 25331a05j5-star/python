n = int(input("Enter the base: "))
p = int(input("Enter the power: "))
result = 1
for i in range(p):
    result = result * n
print("Power =", result)
