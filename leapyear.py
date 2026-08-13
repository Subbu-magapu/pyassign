x= int(input("enter a number="))

if x%4==0 and x%100!=0 or x%400==0:
    print("its an leap year")


else:
    print("its not an leapyear")