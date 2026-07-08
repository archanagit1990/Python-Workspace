#while lop to print from 10 to 1

# j=10
# while(j>=1):
#     print(j)
#     j=j-1   

#while loop to print from 1 to 10

# i=1
# while (i<=10):
#     print (i)
#     i=i+1
    
# #while loop to print even numbers from 1 to 20

# i=2
# while (i<=20):
#     print (i)
#     i=i+2

# #while loop to print odd numbers from 1 to 20
# i=1
# while (i<=20):
#     print (i)
#     i=i+2


# #while loop to print sum of first 10 numbers
# i=1
# sum=0
# while (i<=10):
#     print (i)
#     sum =sum+i
#     i=i+1
# print (sum)

# #while loop to print sum of first 10 even numbers
# i=0
# sum=0
# while (i<=20):
#     print (i)
#     sum =sum+i
#     i=i+2
# print (sum)

# #while loop to print sum of first 10 odd numbers
# i=1
# sum=0
# while (i<=20):
#     print (i)
#     sum =sum+i
#     i=i+2
# print (sum)

#Factorial of a number using while loop

#number = int(input("Enter a number: "))
# i=1
# factorial=1
# while i<=number:
#     factorial=factorial*i
#     i=i+1
# print("Factorial is ",factorial)

#sum of digits of a number using while loop
number = int(input("Enter a number: "))
sum=0
while number>0: #while loop to check number is greater than 0
    digit=number%10 #reminder
    sum=sum+digit
    number=number//10 #quotient
print("Sum of digits is ",sum)