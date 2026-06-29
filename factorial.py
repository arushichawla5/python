n=5
i=0
p=1
# while i<=n:
#     p=p*i
#     i=i+1
# print(p)
    
def fact(n):
    res=1
    # i=1
    # while i<=n:
    #     res=res*i
    #     i=i+1
    for i in range(1,n+1):
        res = res*i

    return res

result=fact(0)
print(result)
    


