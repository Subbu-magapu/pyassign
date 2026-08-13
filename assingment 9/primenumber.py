x= int(input("enter the number"))
count=0

if x>1:
    for i in range(1,x+1):
        if x%i==0:
            count+=1

    if count==2:
        print("prime number")
    else:
        print("not a prime number")

else:
    print("not a prime number 2222")