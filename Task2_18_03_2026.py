"""
1.Write a program that reads a set of integers,
and then prints the sum of the even and odd integers.

a=int(input("Enter the number:"))
even=0
odd=0
while a>0:
    r=a%10
    if r%2==0:
        even+=r
    else:
        odd+=r
    a//=10
print("sum of the even integers:",even)
print("sum of the odd integers:",odd)

#output
Enter the number:8438101623
sum of the even integers: 28
sum of the odd integers: 8

a= int(input("Enter the number:"))
even=0
odd=0
for i in range(1,a+1):
    if i%2==0:
        even+=i
    else:
        odd+=i
print("sum of the even number:",even)
print("sum of the odd number:",odd)
#output
Enter the number:10
sum of the even number: 30
sum of the odd number: 25
"""
"""
2.  Write a program that prompts
the user to input a positive integer. It should then print the multiplication
table of that number. 

a=int(input("Enter the number:"))
for i in range(1,11):
    print(i,"*",a,"=",i*a)
#output
Enter the number:3
1 * 3 = 3
2 * 3 = 6
3 * 3 = 9
4 * 3 = 12
5 * 3 = 15
6 * 3 = 18
7 * 3 = 21
8 * 3 = 24
9 * 3 = 27
10 * 3 = 30
"""
"""
3.Write a program to find the factorial value of any number
entered through the keyboard. 

a=int(input("Enter the number:"))
fact=1
for i in range(1,a+1):
    fact*=i
print("factorial: ",fact)
#output
Enter the number:5
factorial:  120
"""
"""
4.Write a program to print all alphabets from a to z
"""
"""
for i in range(97,123):
    print(chr(i))
print()
5.Write a program to print reverse alphabets from Z to A
for j in range(90,64,-1):
    print(chr(j))
    """
"""
6.Write a program to print the ASCII values
for i in range(255):
    print(chr(i))   
"""
"""
7.Convert the following while loop to the corresponding for loop        
int m = 5, n = 10;
while (n>=1)
{
System.out.println(m*n);n--;}
 
n=10
m=5
while n>=1:
    print(n*m)
    n=n-1
#output
50
45
40
35
30
25
20
15
10
5
"""
"""
8.Write a Java program to check whether a number is a Harshad
Harshad Number or not. Number 200 is a Harshad Number
because the sum of digits (2+0+0 = 2) and 200 is divisible by 2

a=int(input("Enter the number :"))
temp=a
r=0
while temp>0:
    r+=temp%10
    temp//=10
if a%r==0:
    print(a,"is a Harshad Number")
else:
    print(a,"is not a Harshad Number")
#output
Enter the number :200
200 is a Harshad Number
"""
"""
9.To find sum of divisors in the given number
if the number is 10 then the sum of the divisors is 1+2+5+10=18

a=int(input("Enter the number:"))
sum=0
for i in range(1,a+1):
    if a%i==0:
        sum+=i
print(sum)
#output
Enter the number:10
18
"""
"""
10.Write a program to check whether the given number is palindrome or not.
Palindrome is a number when reversed it gives the same number. Example 1:
If the number is 121 Reverse is 121 Hence, 121 is a Palindrome Example 2:
If the number is 438 Reverse is 834 Hence, 438 is not a Palindrome

a=int(input("Enter the number:"))
temp=a
reverse=0
while temp>0:
    r=temp%10
    reverse=(reverse*10)+r
    temp//=10
if reverse==a:
    print(a,"is a Palindrome")
else:
    print(a,"is not a Palindrome")
#output
Enter the number:121
121 is a Palindrome

Enter the number:438
438 is not a Palindrome
"""
"""
11.which prints if a number
is an Armstrong number or not. 153 is an Armstrong number. 13+53+33 = 153.

a=int(input("Enter the number:"))
temp=a
power=0
while temp>0:
    power+=1
    temp//=10
temp=a
sum=0
while temp>0:
    r=temp%10
    sum+=r**power
    temp//=10
if sum==a:
    print(a,"is an Armstrong number")
else:
    print(a,"is not an Armstrong number")
#output
Enter the number:153
153 is an Armstrong number

Enter the number:153
153 is an Armstrong number
"""
