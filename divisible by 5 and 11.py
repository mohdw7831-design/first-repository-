num=int(input("enter a number: "))
if(num%5==0 and num%11==0):
    print("divisible by 5 and 11",num)
elif(num%5==0):
    print("divisible by 5",num)
elif(num%11==0):
    print("divisible by 11",num)
else:
    print("not divisible by anyone",num)