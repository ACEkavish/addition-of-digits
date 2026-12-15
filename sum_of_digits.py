a=int(input("Enter a number a: "))
no=0
print("the number is ", a)
while a>0:
    rem=a%10
    no=no+rem
    a=a//10
print("the sum of digits is ", no)