# a=10  #global variable

# def something():
#     a=15    #local variable
#     globals()['a']=20
   
#     print("inside: ",a)

# something()

# print("outside", a)

x=20
def update():
    x=10
    print("inside: ",x)

update()
print("outside: ",x)