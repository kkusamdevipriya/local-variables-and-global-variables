#global and local variables
#a variable is function outside and inside the function is called
#a variable defined the function is acess to the entire global space is called global variable
#first model
'''a=3
def check1():
    print("inside value is",a)
check1()
print("outside value is",a)'''

'''#second model
a=4
def check2():
    a=5
    a=a**2
    print("inside value is",a)
check2()
print("outside value is",a)'''

'''#third model
a=5
def check3():
    a=7
    print("inside value is",a)
    a=10
    print("updated value is",a+5)
    b=12
    b=b+a
    print("value of b is",b)
check3()
print("a value is",a)
print("b value is",b)

#usage of global keyword
#when user wants to acess to the global variable inside the function directly and califorward the updated value and then we need to use global variable
a=5
b=12
def final():
    global a
    print("inside value is",a)
    a=10
    print("updated value is",a)
    global b#we can use globala,b
    b=15
    b=b+a
    print("value of b is",b)
final()
print("a value is ",a)
print("b value is",b)'''

'''#genrators
#list comphrension and genrator difference using star in genrator
a=[i for i in range(16)]#expression,variables,collection
print(a)
print(type(a))

a=[i for i in range(16)]
print(*a)
print(type(a))

a=(i for i in range(16))
print(*a)#we can remove it provide exactly
print(list(a))
print(tuple(a))
print(set(a))'''

'''#a genrator using yield keyword vs return
#return will terminate the function where ass yeild can pass the function and go on with every sucessive iteration
a,b=[int(x) for x in input("enter the values:").split(",")]#()we can use
def check(a,b):
    while a<b:
        #yield a#it prints different here
        a=a+1
        yield a
print(*check(a,b))#it repeats

a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
  while a<b:
    a=a+1
    #return a
  return a
print(check(a,b))#here we dont use star it terminates and retuen single num'''

'''#yiels vs return
def mygen():
    #return "python"
    #return "java"
    #return "ds"
    return "python,"java","ds"
print(*mygen())'''

'''def mygen():
   yield "vij"
   yield "hyd"
   yield "vizag"
print(*mygen())
#next()
d=mygen()
print(next(d))
print(next(d))
print(next(d))
print(next(d))'''


     
