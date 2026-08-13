x=int(input("enter a value="))
y=int(input("enter a value="))
z=input("enter a values(+,-,//,*)")

if z=="+":
    def a(x,y):
        return x+y
    result=a(x,y)
    print(result)

elif z=="-":
    def b(x,y):
        return x-y
    result=b(x,y)
    print(result)

elif z=="//":
    def c(x,y):
        return x//y
    result=c(x,y)
    print(result)
    
elif z=="*":
    def d(x,y):
        return x*y
    result=d(x,y)
    print(result)

else:
    print("not identify")        