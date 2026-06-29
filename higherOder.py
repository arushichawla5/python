# def square(n):
#     return n*n

# def cube(num):
#     return num*num*num

# def operate(nums,operation):
#     # return operation(num) # square(num)

#     for i in nums:
#         res=operation(i)
#         print(res)


# nums=[5,6,7]
# res=operate(nums,square)
def square(num):
    return num*num

def operate(nums,operation):
    for i in nums:
        res=operation(i)
        print(res)

nums=[2,3,4,5]
operate(nums,square)



 
