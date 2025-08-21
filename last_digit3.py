num = int(input("enter any number : "))

ld = abs(num) % 10
if ld == 5:
    if(num % 7 == 0):
        print("number is divisble by 3 and last digit is 4")
else:
    print("incorrect")