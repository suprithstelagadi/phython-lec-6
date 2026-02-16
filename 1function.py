
   #function defination
def calc_sum(a,b):               #def funct_name(parameter1,parameter2):
    return a + b

 #function calling 
sum= calc_sum(2,3)               # funct_name(argument1,argument2)
print(sum)  #output: 5

print("$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$")


def call_hello():
    print("Hello, World!")

call_hello()    
call_hello()
op= call_hello()
print(op)


print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")


#function to find average of 3 numbers

def avg(a,b,c):
    sum=(a+b+c)
    average=sum/3
    return average


x=int(input("enter the 1st number:"))
y=int(input("enter the 1st number:"))
z=int(input("enter the 1st number:"))

total_avg= avg(x,y,z)

print("total average is:",total_avg)


print("&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&")



#print the length of the list(list as paramter)
cities=["delhi","mumbai","chennai","chikkamaglore","bagalkot","shivamogga"]
heros=["ironman,","batman","capatian","hulk","siperman"]



def print_name(list):
    print(len(list))




print_name(cities)
print_name(heros)


print("&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&")


  #print the elements of the list in a single line(list as parameter)

list =[1,2,3,4]

def print_list():               #defination of funct
    for element in list:
        print(element,end=" ")
        # print(element)

print_list()       #calling funct


print("************************************")



#find the factorial of n(n is a parameter)


def factorial(n):
    fact=1
    i=1
    while i<=n:
        fact=fact*i
        i=i+1
    print(fact)
x=int(input("enter the number:"))
factorial(x)




def factorial(num):
    fact=1
    for i in range(num,0,-1):       #for num in range(num,0,-1):
        fact=fact*i                      #fact=fact*num
    print(fact)                     #print(fact)

x=int(input("enter the number:"))
factorial(x)

print("************************************")




# concert USD to INR(hint 1$= 83 rs)


def convert_usd_to_inr():
    usd = float(input("Enter the USD amount: "))
    inr = usd * 83
    print(f"{usd}$ USD is equal to {inr} INR")
    # print("the usd value is:",usd)
    # print("the inr value is:",inr)
    print("the converted value of usd to inr is:",inr)

convert_usd_to_inr()




print("************************************")





def oddoreven(num):
    if num%2==0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")


x=int(input("enter the number:"))
oddoreven(x)


print("************************************")
