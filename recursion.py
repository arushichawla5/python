# import sys
# from time import sleep
# sys.setrecursionlimit(30)
# print(sys.getrecursionlimit())

# count = 1
# def greet():
#     global count
#     print("hello",count)
#     count=count+1
#     sleep(0.2)

#     greet()

# greet()

# def count(n):
#     if n>10:
#         return
    
#     count(n+1)
#     print(n)
    
# count(1)


def fact(n):
    if  n==0:
        return 0
    return n * fact(n-1)

ans=fact(4)
print(ans)