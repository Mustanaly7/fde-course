# Practice: how decorators work
# 1. Predict the output

# def announce(func):
#     def wrapper(total):
#         print("before")
#         result = func(total)
#         print("after")
#         return result

#     return wrapper


# @announce
# def add_delivery(total):
#     print("inside")
#     return total + 350

# print(add_delivery(1000))

# 2. The missing return
#  return was missing in the func(total)
# it is supposed to be returned, as it executes the func and calculates total
def log_call(func):
    def wrapper(total):
        print("Calling the function")
        return func(total)

    return wrapper


@log_call
def add_delivery(total):
    return total + 350

print(add_delivery(1000))
