#Anonymous function- Anonymous functions are nameless functions we use a keyword called as "lambda" to create anonymous functions.
#write a function to calculate 2*x+5 where x=5
#task
'''def f(x):
    print(2*x+5)
f(5)'''

'''def f():
    x=int(input("value"))
    print(2*x+5)
f()'''

#syntax of anonymous functions
#a=lamda arg:expr

'''a=lambda x:2*x+5
print(a(5))'''


'''a=int(input("a value"))
b=lambda x:2*x+5
print(b(a))'''


'''a=lambda x,y:x*y
print(a(5,8))'''

'''a=int(input("a value"))
b=int(input("b value"))
c=lambda x,y:x*y
print(c(a,b))'''

#task2 small letters to capital letters
'''a="python"
b=lambda a:a.upper()
print(b(a))'''

'''a=lambda a:a.upper()
print(a("python"))'''

'''a=input("data")
b=lambda a:a.upper()
print(b(a))'''

#task3 first name and lastname
'''fname=input("first name is")
lname=input("last name is")
a=lambda fname,lname:fname+" "+lname
print(a(fname,lname))'''

#task4 using Generator
'''a=input("fname")
b=input("lname")
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''

'''a,b=[x for x in input("enter the names").split(",")]
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''


#filter()
'''a=[2,5,7,8,9,11,20,30,40]
if a%2==0:
    print(a)'''#error

'''a=[2,5,7,8,9,11,20,30,40]
for i in a:
    if i%2==0:
        print(i,end=" ")'''

'''a=[2,5,7,8,9,11,20,30,40]
b=list(filter(lambda x:x%2==0,a))
print(b)'''

'''a=[[],(),set(),{}," ",None,3,4.5,"python",6+9j,True,False]
b=list(filter(None,a))
print(b)'''

#map()- each object from a collection and forms a new collection.

'''a=[10,5,7,8,15,20,40,100,98]
b=[4,6,12,25,40,80,35,1,98]
c=list(map(max,a,b))
print(c)
d=list(map(min,a,b))
print(d)'''
        
