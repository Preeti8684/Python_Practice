print("Hello world")

print("""Hello world  
 ghdfkjbvk
 hjgfjhdfkf""")

'''jgiubhjj
hgugugb'''
# akbdvj
"""jaehfiuff
kjdbsfkjfnd
"""
# 1
name=str(input("what is your name?: "))
age=int(input("Enter the age? :"))
add=str(input("what is your address?: "))
# 2  swap
a=10
b=8
c=a
a=c
a=b
b=c
# methord 2 : a,b=b,a
print("a",a,",","b",b)
#3 float to int
f=5.6
f=int(f)
print (f)
# 4 take detail and print

# 5 take int and covert in float
g=int(input("Enter a number:"))
g=float(g)
print(g)

# Arithmetic operators + - * // / ** %
#logical &&  ||  !
#comparision  < > <= >= != ==
#assignment = += -= *= /=
#identity is  is not
#bitwise & | ^ >>  <<
# membership in  not in

# conditional statements
#if
# if -else
# if - elif -else
# nested if
# short hand if
marks=97
if marks>90 : print("You get your phone ")
#short hand if else
marks =87
print("you will go to trip ") if marks>=90 else print("no phont for a month ")

# loops
#for
#while
n=0
while n<=10:
    print(n)
    n=n+1

# while true
while True:
     num1=int(input("Enter a number:"))
     num2=int(input("Enter another number:"))
     num3=int(input("Enter another number:"))
     print(num1+num2+num3)
     repeat=str(input("Do you want to continue?:"))
     if repeat=="yes":
         break

#1 sum even upto 50
sum_ev=0
for i in range(1,50):
    if 2%i==0:
        sum_ev+=i
print("sum of even number",sum_ev)
# 2 squred number
for i in range(1,21):
    print(i,"=",i**2)

# 3 while 10 odd add
t=1
sum=0
while t<10:
     if t%2!=0:
         sum+=t
     t+=1

# 4  divide by 8 and 10 upto 100
for i in range(1,101):
    if i%8==0 & i%12 ==0:
        print(i)

# 5 billing system
total=0
while True:
    name1 = str(input("what is your name?: "))
    while True:
      quantity=int(input("Enter the quantity?:"))
      item=input("Enter price of item :")
      repeat=input("Do you want to continue?:")
      if repeat.lower()=="no":
         break
      total+=int(item*quantity)
    print("Total bill:",total)
    repeat1=input("Do you want to continue for next coustomer?:")
    if repeat1.lower()=="no":
        break

for i in range(1, 6):
    for j in range(5 - i):
        print(" ", end=" ")   # print spaces
    for k in range(i):
        print("*", end=" ")   # print stars
    print()  # move to next line
# string
# .len(var) .count("o") a.upper() a.lower() a.index("o") also range
#a.capitalize() a.find("l")  a.format(var)  a.title() a..center(10,*)
# a.casefold() a.isallnum() a.isalpha() isdecimal() islower()
name2="John"
d="My name is {}"
print(d.format(name2))

# lists are mutable , ordered , [, ,] , multiple datatypes use
# slicing lists
# a.count("") ,a.append("") , a.insert(1,"") , a.remove("") , a.pop(1)
#a.index("") ,a.extend(other list ) , a.reverse() ,a.sort() ,a.clear()
# list comprehension l1=[""]  if copy in other l2=[i for i in l1 if <5]
# problems
A = ["Rosss","Ranchel","Monica","Joe"]
A[0],A[3] =A[3] ,A[0] # swap
A.insert(1,"Phoebe")
A.pop(2)
B=[13,712,10]
# mult
mul=1
for i in B:
    mul*=i
print(mul)
B.sort()
print(B[-1]) # largest value

# tuples un-mutable ordered (, ,)
# dictionary {key:value,}