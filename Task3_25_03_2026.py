"""
1.PROGRAM – LARGEST, SMALLEST AND SUM OF ELEMENTS
– SINGLE DIMENSIONAL ARRAY
Write a program to input integer elements into
an array of size 20 and perform the following operations:
(i) Display largest number from the array.
(ii) Display smallest number from the array.
(iii) Display sum of all the elements of the array
a=[]
n=int(input("Enter the size of the number: "))
for i in range(1,n+1):
    x=int(input("Enter the number: "))
    a.append(x)
print(a)
def largest(a):
    a.sort()
    print(a[-1])

def smallest(a):
    print(a[0])

def add(a):
    sum=0
    for i in a:
        sum+=i
    print(sum)

largest(a)
smallest(a)
add(a)
"""
"""
2.  PROGRAM – SINGLE DIMENSIONAL ARRAY
Write a program to input and store roll numbers, names and marks in 3 subjects of
n number students in five single dimensional array and
display the remark based on average marks as given
below:(the maximum marks in the subject are 100)
average marks=Total Marks /3 
Average marks  Remarks
 85-100             EXCELLENT 
75-84                DISTINCTION
 60-74               FIRST CLASS
 40-59               PASS
 Less than 40 POOR
"""

name=[]
roll_number=[]
marks=[]
n=int(input("Enter the number of student : "))
print("Enter the all students name : ")
for i in range(0,n):
    x=str(input("Enter the student name : "))
    name.append(x)
for i in range(0,n):
    x=int(input("Enter the student roll number : "))
    roll_number.append(x)
n=n*3
for i in range(0,n):
    x=int(input("Enter the three subject mark within 100 :"))
    marks.append(x)
print(name)
print(roll_number)
print(marks)
first=0
second=0
third=0
fourth=0
fifth=0
for i in range(0,n):
    if i<3:
        first+=marks[i]
    elif i<6:
        second+=marks[i]
    elif i<9:
        third+=marks[i]
    elif i<12:
        fourth+=marks[i]
    else:
        fifth+=marks[i]
first_average=first/3
second_average=second/3
third_average=third/3
fourth_average=fourth/3
fifth_average=fifth/3
"""result=[]
result.append(first)
result.append(second)
result.append(third)
result.append(fourth)
result.append(fifth)
print(result)
"""
if first_average >=85 and first_average <=100 :
    print("Excellent")
elif first_average >=75 and first_average <=84:
    print("Distinction")
elif first_average >=60 and first_average <=74:
    print("First class")
elif first_average >=40 and first_average <=59:
    print("Pass")
else:
    print("Poor")
if second_average >=85 and second_average <=100 :
    print("Excellent")
elif second_average >=75 and second_average <=84:
    print("Distinction")
elif second_average >=60 and second_average <=74:
    print("First class")
elif second_average >=40 and second_average <=59:
    print("Pass")
else:
    print("Poor")
if third_average >=85 and third_average <=100 :
    print("Excellent")
elif third_average >=75 and third_average <=84:
    print("Distinction")
elif third_average >=60 and third_average <=74:
    print("First class")
elif third_average >=40 and third_average <=59:
    print("Pass")
else:
    print("Poor")
if fourth_average >=85 and fourth_average <=100 :
    print("Excellent")
elif fourth_average >=75 and fourth_average <=84:
    print("Distinction")
elif fourth_average >=60 and fourth_average <=74:
    print("First class")
elif fourth_average >=40 and fourth_average <=59:
    print("Pass")
else:
    print("Poor")
if fifth_average >=85 and fifth_average <=100 :
    print("Excellent")
elif fifth_average >=75 and fifth_average <=84:
    print("Distinction")
elif fifth_average >=60 and fifth_average <=74:
    print("First class")
elif fifth_average >=40 and fifth`_average <=59:
    print("Pass")
else:
    print("Poor")
