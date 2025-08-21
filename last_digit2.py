num = int(input("enter any number : "))

ld = abs(num) % 10
if ld == 4:
    if(num % 3 == 0):
        print("number is divisble by 3 and last digit is 4")
else:
    print("incorrect")