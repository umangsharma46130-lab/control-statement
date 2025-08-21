angle1 = int(input("enter the first angle: "))
angle2 = int(input("enter the second angle: "))
angle3 = int(input("enter the third angle: "))
if angle1<=90 and angle2<=90 and angle3<=90 and (angle1 + angle2 + angle3 == 180):
   print("it is a right angle")
elif angle1>90 or angle2>90 or angle3>90:
       print("it is an obtuse angle")
else:
     print("triangle is acute ")