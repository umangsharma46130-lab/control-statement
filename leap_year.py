year = int(input("enter the year : "))
if (year % 4 ==0 and year % 100 != 0) or (year % 400 == 0):
    print("enter year is leap year ")
else:
    print("enter year is not leap year")
