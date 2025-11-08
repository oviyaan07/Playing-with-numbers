num1=int(input("enter a number"))
num2=int(input("enter a number"))
if num1>num2:
    greater=num1
else:
    greater=num2
while True:
    if (greater%num1==0) and (greater%num2==0):
        lcm=greater
        break
    greater=greater+1
print(f"lcm of {num1} and {num2} is {lcm}")