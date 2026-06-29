# n=5
# match n:
#     case 1:
#         print("one")
#     case 2:
#         print("Two")
#     case 3:
#         print("three")
#     case _:
#         print("incorrect")

n=17
match n%3:
    case 0:
        print("divisible by 3")
    case 1:
        print("Remaider 1")
    case _:
        print("not divisible")