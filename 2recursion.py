#revers of string


x= (input("enter the number:"))

reversed_x= x[::-1]

print(reversed_x)



print("*********************")

# function calls itself is called recursion

def show(n):
    if n==0:             #base condition
        return 
    print(n)
    show(n-1)
    
show(5)

print("*********************")



#using recursion printing factorial of number

def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)

n= int(input("enter the number"))
factorial = fact(n)
print(f"{n} factorial is {factorial}")


print("*********************")

n=5
fact=1
for n in range(n,0,-1):
    fact=fact*n
print(fact)
    


print("*********************")

n=5
factorial=1
for i in range(1,n+1):
    factorial*=i
print(factorial)


print("*********************")

#sum of n numbers


def sum(n):
    if n == 0:
        return 0
    else:
        n=n+sum(n-1)
        return n
     
n=5
addition = sum(n)
print(addition)