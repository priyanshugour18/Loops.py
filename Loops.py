#MEMBERSHIP OPERATOR (for and while loop)
# for loop 

# for i in range(20,71):
#     print(i)

# for i in range(-20,21):
#     print(i)

# for i in range(80,-51,-1):
#     print(i)


     #table of any number
# for i in range(7,71,7):
#     print(i)

# a = int(input("enter a number: "))
# for i in range(a,a*10+1,a):
#     print(i)


# loop for print to 0 - 10
#for i in range(11):
#    print(i)


# loop for print to 1 - 10
# for i in range(1,11):
#     print(i)


#  reverse loop
# for i in range(10,0,-1):
#     print(i)


# loop fo4 print only even numbers
# for i in range(1,50):
#     if i % 2 == 0:
#         print(i)


# for even numbers 
# for i in range(1,50):
#     if i % 2 != 0:
#         print(i)


# loop to print multiplication table of any number
# number = int(input("Enter a number: "))

# for i in range(1,11):
#     print(f"{number} * {i} = {number * i}")

      # (or)

# n = int(input("Enter a number: "))
# for i in range(1,11):
#     product = n * i
#     print(product)


# CALCULATE THE SUM OF NUMBER FROM 1 - 100
# sum = 0
# for i in range(1,101):
#     sum = sum + i
#     print("sum is ", sum)


# print eachh character of string using loop
# n = "python is developed in year 1991"

# for i in n:
#     print(i)


# print number from 1- 100 that are divisible by 5
# for i in range(1,101):
#     if i % 5 == 0:
#         print(i)


# print sum of natural numbers usimg while loop
# n = int(input("Enter a number: "))
# i = 1
# sum = 0
# while(i<=n):
#     sum += i
#     i += 1
#     print(sum)

  #  LEVEL 2 (INTERMEDIATE)

#Q.1 take a number from a user and print its multipication table 
# n = int(input("Enter a number: "))

# for i in range(1,11):
#     table = n * i
#     print("table is = ", table)



# Q.2 find factorial of a numuber
# n = int(input("Enter a number: "))
# factorial = 1
# for i in range(1,n+1):
#     factorial *= i
# print("factorial is ", factorial)


#Q.3 count how many numbers aer btw 1 - 100
#count = 0
# for i in range(1,101):
#     count += 1 
#     print("total count is ", count)

    #using while loop
# i = 1
# count = 0

# while i <= 20:
#     count += 1
#     i += 1
#     print(count)


# Q.4 count the number of digit in given number using while loop

# n = int(input("Enter a number: "))

# count = 0

# while n > 0:
#     count += 1
#     n //= 10
# print(count)
    

#Q>5 calculate sum of a digit of a given number.

# n = int(input("ENter a number: "))
# total = 0

# while n > 0:
#     digit = n % 10
#     total += digit
#     n //= 10
# print("sum = ", total)


        #
# n = int(input("enter a number: "))

# for i in range(1,n+1):
#     print("hello")

        #
# n = int(input("enter a number: "))

# for i in range(1,n+1):
#     print(i)
         #

# n= int(input("Enter a number: "))

# for i in range(n,0,-1):
#     print(i)

              #

# n = int(input("enter a number: "))

# for i in range(1,11):
#     print(f"{n} * {i} = {n * i}")

             # sum of all numbers
# n = int(input("enter a number: "))
# sum = 0
# for i in range(1,n+1):
#     sum += i
# print(f"your sum till {n} is {sum}")

           #factorial
# n = int(input("enter a number: "))
# fact = 1

# for i in range(1,n+1):
#     fact *= i
# print(fact)

        #

# n = int(input("enter a number: "))
# sum = 0
# for i in range(1,n+1):
#     if n % i == 0:
#      sum += i
#     print(sum)

      #
# n = int(input("enter a number: "))
# sum = 0
# for i in range(1,n//2+1):
#     if n % i == 0:
#      sum += i
# print(f"your sum is {sum}")

          #    perfect number
# n = int(input("enter a number: "))
# sum = 0

# for i in range(1,n):
#     if n % i == 0:
#         sum += i

# if sum == n:
#     print("perfect number")
# else:
#     print("not a perfect number")


          #

# BREAK :  it stops any iteration completely

# for i in range(1,6):
#     print("how are you")
#     if i == 3:
#         break


# for i in range(1,6):
#     if i == 3:
#         break
# print("hello")


# for i in range(1,6):
#     print("how are you")
#     if i == 3:
#         break
# else:
#     print("loop is not encountered")

      # CONTINUE STATEMENT

# for i in range(1,101):
#     if i % 2 != 0:
#         continue
#     print(i)
           #     find a character
# text = input('Enter your string: ')
# target = input('Enter your target character: ')
# count = 0
# for ch in text:
#     if ch == 'a':
#         count +=1
#         print(ch)
# print(count)

         #     count lower case and upper case
# str = input("enter your string")
# lower = 0
# higher = 0
# for ch in str:                       # 3 times
#     if ch >= 'a' <= 'z':
#         lower += 1
#     elif ch >= 'A' <= 'Z':
#         higher += 1
# print(lower)
# print(higher)

 
    # approach 2    composite and prime number
# n = int(input("enter a number: "))

# for i in range(2,n//2+1):
#     if n%i == 0:
#         print("your number is composite:")         # 3 times
#         break
# else:
#   print("prime number")


         # HCF 
# a = int(input("enter a number1: "))
# b = int(input("enter a number2: "))

# if a > b:
#     for i in range(b,0,-1):
#         if a % i == 0 and b % i == 0:             # 4 times
#             print(f"HCF is {i}")
#             break
# else:        
#  for i in range(a,0,-1):
#         if a % i == 0 and b % i == 0:
#             print(f"HCF is {i}")
#             break


               #LCM of two number
# a = int(input("enter a number1: "))
# b = int(input("enter a number2: "))

# if  a > b:                             
#     for i in range(1,b+1):
#         if a*i % b ==0:
#             print(f"LCm is {a*i}")
#             break                        # 5 times

# else: 
#     for i in range(1,a+1):
#         if b*i % a ==0:
#             print(f"LCm is {b*i}")
#             break  

                # 
# n = int(input("enter number1: "))

# for i in range(1, n+1):
#     if i * i == n: 
#      print(f"your square root is {i}")
#      break
# else:
#    print(f"{i} not a perfect square")
    
          #
# n = int(input("ENter a number: "))
# total = 0

# while n > 0:
#     digit = n % 10
#     total += digit
#     n //= 10
# print("sum = ", total)

    #or
# n = input("enter number: ")
# sum = 0
# for i in str(n):
#     sum = sum + int(i)
# print(sum)

# n = input("enter number: ")
# power = len(str(n))
# sum = 0

# for i in str(n):
#     sum += int(i) ** power
# if n == sum:
#     print(f"{n} is an armstring number")
# else:
#     print(f"{n} is not an armstrong number ")


   # if sum of sigit multiplication of 7
# n =int(input("enter a number:"))
# sum = 0
# for i in range(1,n+1):
#     if i % 7 == 0:
#         sum += i
# print(sum)


     # count number of consonents
# n = input("enter your str: ")
# count = 0

# for i in n:
#     if i not in "aeiouAEIOU":
#         count += 1

# print(count)

   #   count numbers  in string using loop
# str = input("neter your str: ")
# count = 0
# for i in str:
#     if '0' <= i <= '9':
#         count += 1
# print(count)


    # sum of even numbers which is not divisible by 4
# n = int(input("enter a numer: "))
# sum = 0
# for i in range(1,n+1):
#     if i % 2 == 0 and i % 4 !=0:
#          sum += i
# print(sum)

         ### pactice set

     ##Q.1 the weather of a city is recorded for 7 days . enter 'R' for rainy day and 'N' for a dry day
# n = int(input("enter no of days: "))
# rainy_day = 0
# dry_day = 0
# for i in range(1,n+1):
#     day = input("enter R or D: ")
#     if day == 'R':
#         rainy_day += 1
#     elif day == 'D':
#         dry_day += 1

# print("toatl days are", i)
# print("rainy_days are ", rainy_day)

# print("dry_days are ", dry_day)

       ##or using while loop
# n = int(input("enter no of days: "))
# rainy_day = 0
# dry_day = 0
# i = 1
# while i <= n:
#     day = input("enter R and D: ")

#     if day == 'R':
#         rainy_day += 1

#     elif day == 'D':
#           dry_day += 1
#     i += 1
# print("rainy_days are ", rainy_day)

# print("dry_days are ", dry_day)


     ## q.2 a teacher enter marks of 10 students. a student who score 40 or more is pass
     ## wwrite a program to find how many student passed and how many failed

# n = int(input("enter no of students: "))
# passed = 0
# failed = 0

# i = 1

# while i <= n:
#     marks = int(input("enter marks: "))

#     if marks >= 40 and marks <= 100:
#         passed += 1
    
#     else:
#         failed += 1

#     i += 1
# print("total no students are", n)
# print("passed students are:", passed)
# print("failed students are:", failed)


        # or using for loop
# n = int(input("enter no of students: "))
# passed = 0
# failed = 0

# for i in range(1,n+1):
#     marks = int(input("enter marks: "))

#     if marks >= 40 and marks <= 100:
#         passed += 1

#     elif marks < 40:
#         failed += 1
#     else:
#         print("number is out of range")

# print("total no of studnts are:", n)
# print("total passed students are", passed)
# print("total no of failed students are", failed)


     ##Q.3  daily step traker
     ## A person records their steps for 7 days
     ## write a program to find
     ## 1. The total steps, 2. THE lowest step recorded in a day
     ## 3. The number of days with 6000 or more steps


# n = int(input("enter no of days: "))

# total = 0
# lowest = -1
# days = 0
# for i in range(1,n+1):
#     steps = int(input("enter no of steps: "))
#     total = total + steps

#     if lowest is -1 or steps < lowest:
#         lowest = steps

#     if steps >= 6000:
#         days += 1
# print("total no of steps are:", total)
# print("lowest steps are :", lowest)
# print("no of days with 6000 or more steps are:", days)

     ## using while loop
# n = int(input("enter no of days: "))

# total = 0
# lowest = -1
# days = 0
# i = 1
# while i <= n:
#     steps = int(input("enter no of steps: "))
#     total = total + steps

#     if lowest is -1 or steps < lowest:
#         lowest = steps

#     if steps >= 6000:
#         days += 1
#     i += 1
# print("total no of steps are:", total)
# print("lowest steps are :", lowest)
# print("no of days with 6000 or more steps are:", days)



     ##Q.4 Petrol pump sales
     ## At petrol pump, the litres of petrol filled by each vehicle are entered.
    ## Entries continues until the user enters -1
    # write a program to Find
    # . the number of vehicles
    # . the total liters of petrol sold
    # . The number of vehicles that filled more than 20 litres

# n = int(input("enter no of vehicles: "))
# total_litres = 0
# no_vehicles = 0
# for i in range(1,n+1):
#     litres = int(input("enter petrol in litres: "))
#     total_litres += litres

#     if litres > 20:
#         no_vehicles += 1

# print("total no of vehicles:",n )
# print("total litres of petrol sold:", total_litres)
# print("vehicles with 20+ litres petrol:", no_vehicles)


     ## or using while loop
# n = int(input("enter no of vehicles: "))
# total_litres = 0
# no_vehicles = 0
# i = 1
# while i <= n:
#     litres = int(input("enter petrol in litres: "))
#     total_litres += litres

#     if litres > 20:
#         no_vehicles += 1

#     i += 1

# print("total no of vehicles:",n )
# print("total litres of petrol sold:", total_litres)
# print("vehicles with 20+ litres petrol:", no_vehicles)


     ##Q.5 Quiz result 
     ##A quiz has 10 questions . FOR each question, enter c for correct or w for wrong.
     ## calculate the percentage and display whether the student passes (60% or more)or fail

# score = 0

# for i in range(1,11):
#     ans = input("Enter C for correct or w forr wrong: ")

#     if ans == 'C':
#         score += 1

# per = (score/10) * 100

# print("score =", per, "%")

# if per >= 60:
#     print("Pass")
# else:
#     print("Fail")


     ## using while loop
# n = int(input("enter number: "))
# score = 0
# i = 1
# while i <= n:
#     ans = input("Enter C for correct or w forr wrong: ")

#     if ans == 'C':
#         score += 1
#     i += 1

# per = (score/10) * 100

# print("score =", per, "%")

# if per >= 60:
#     print("Pass")
# else:
#     print("Fail")


     ##Q.5  daily water intake goal

# n = int(input("enter times of : "))
# total = 0
# times = 0

# for i in range(1,n+1):
#     water = int(input("enter water in ml: "))
#     total += water
#     times += 1

#     if total >= 3000:
#       break  

# print("times of =", times)
# print("water in ml=", total)
# print("Goal  achieved")


        ## using while loop

# n = int(input("enter times of : "))
# total = 0
# times = 0
# i = 1
# while i <= n:
#     water = int(input("enter water in ml: "))
#     total += water
#     times += 1
#     i += 1
#     if total >= 3000:
#       break  

# print("times of =", times)
# print("water in ml=", total)
# print("Goal  achieved")


     ### arm strong number
# n = int(input("enter number: "))
# copy = n
# digits = len(str(n))
# sum = 0

# while n > 0:
#     digit = n % 10

#     sum += digit**digits
#     n = n // 10

# if copy == sum:
#     print("armstrong number")
# else:
#     print("not an armstrong number")