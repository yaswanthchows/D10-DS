# year=int(input("enter a year : "))
# if year%400==0 or year%100!=0 and year%4==0:
#     print(year,"is a leap year")
# else:
#     print(year,"is not a leap year")


# units=int(input("enter the number of units consumed : "))
# total_amount=0
# if units<=100:
#     total_amount=units*2
#     print("total amount to be paid : ",total_amount)
# elif units<=200:
#     total_amount=(units-100)*3+100*2

# else:
#     total_amount=(units-200)*5+100*3+100*2
# print("total amount to be paid : ",total_amount)--->calculate the electricity bill based on the number of units consumed using if-elif-else statements


# a=int(input("enter a number : "))   
# b=int(input("enter a number : "))
# c=int(input("enter a number : "))
# if a+b+c==180:
#     # print("the angles form a triangle")
#     if a==b==c:
#         print("the angles form an equilateral triangle")
#     elif a==b or b==c or a==c:
#         print("the angles form an isosceles triangle")  
#     else:
#         print(" the angles are scalene triangle")
# else:
#     print("the angles do not form a triangle")-->check if the given angles form a triangle and determine the type of triangle using nested if statements



# a=int(input("enter a number : "))   
# b=int(input("enter a number : "))
# c=int(input("enter a number : "))

# if a==b==c:
#     print("the angles form an equilateral triangle")
# elif a==b or b==c or a==c:
#     print("the angles form an isosceles triangle")  
# else:
#     print(" the angles are scalene triangle")--->determine the type of triangle based on the given angles using if-elif-else statements without checking if they form a triangle or not



temp=int(input("enter the temperature  : "))
if temp>0:
    # print("the temperature is above freezing point")
    if temp<30:
        print("the temperature is in the moderate range")
    else:
        print("the temperature is in the hot range")
else:
    print("the temperature is below freezing point")
    
