marks = int(input("enter your marks : "))
if marks >= 85:
    print("grade A+")
elif(marks >= 65 and marks < 85):
    print("grade A")
elif(marks >= 45 and marks < 65):
    print("grade B")
elif(marks >= 25 and marks < 45):
    print("grade C")
else:
    print("FAIL")


