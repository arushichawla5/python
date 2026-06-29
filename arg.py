# def add(n1=3,n2=2): #default values
#     return n1+n2
# ans =add()
# print(ans)

# def add(n1, *n2): #variable length arguments
#     sum=n1
#     for i in n2:
#         sum+=i
#     return sum

# ans=add(4,5,6,7)
# print(ans)


def person(name,**kwlargs):
    print("name: ",name)    
    for k,v in kwlargs.items():
        print(k," : ",v)

person(age=21,name='aarushi',loc='pune',tech='python',course='cse') #keyword arguments

def greet(name,msg="welcome to teluko"):
    print("hello ",name,msg)
greet('navin')
greet('harsh','good to see you again')


