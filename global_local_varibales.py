                    #global and local variables
#variables inside and outside the function is called global and local variables
#A variable define above the function is acceced by the entire global space is called a "global variable"
#A variable is defined inside the variable is called "local variable"

#frst case of global variable
'''a=3
def check():
    print("inside the value is",a)
check()
print("outside value is",a)'''

#second case of global variables
'''a=2
def check1():
    a=5
    a=a**2
    print("inside value is",a)
check1()
print("outside value is",a)'''

#third case of both global and local variables
'''a=4
def check2():
    a=3
    print("inside value is",a)
    a=10
    print("updated value is",a+5)
    b=12#local variable
    b=b+a
    print("value of b is",b)
check2()
print("a value is",a)
print("b value is",b)''' #error:local variables cant acces outside

'''a=4
b=9
def check2():
    a=3
    print("inside value is",a)
    a=10
    print("updated value is",a+5)
    b=12#local variable
    b=b+a
    print("value of b is",b)
check2()
print("a value is",a)
print("b value is",b)'''

#usage of global keyword : when user wants to access the global variable inside the function directly and carryforward 
                          # the updated value even outside the function then we need to use global keyword

#final case of both local and global variables
'''a=4
def final():
    global a,b
    print("inside value is",a)
    a=5
    print("updated value is",a)
    #global b
    b=13
    b=b+a
    print("b value is",b)
final()
print("value of a",a)
print("value of b",b)'''




                          
                        


    

