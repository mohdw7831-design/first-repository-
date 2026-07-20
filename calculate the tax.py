s=int(input("enter a salary"))
if(s>=0 and s<=10000):
    tax=0*s
elif(s>=10001 and s<=20000):
    tax=0.05*s
elif(s>=200001 and s<=500000):
    tax=0.10*s
else:
    tax=0.20*s

print("tax is",tax)