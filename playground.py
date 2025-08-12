##ARGS: MANY POSITIONAL ARGUMENTS:*args stands for arguments
#ADVANCED ARGUMENT(setting default values for optional arguments inside a function header):
# def foo(a=1, b=22, c=5):
#   print(a,b,c)
#    foo(2,87,90)
#output is 2,87,90

#ARGS: MANY POSITIONAL ARGUMENTS:*args stands for arguments
# def add(*args):
#   for n in args:
#       print(n)
#add(n1=5, n2=3)


# def add(*args):
#     sum = 0
#     for n in args:
#         sum += n
#     return sum
#
# print(add(5,5,5))

#**kwargs is used for keyword arguments
# def calculate(n, **kwargs):
#     print(kwargs)
#     # for key, value in kwargs.items():
#     #     print(key)
#     #     print(value)
#     n += kwargs["add"]
#     n *= kwargs["multiply"]
#     print(n)
#
#    # print(kwargs["add"])
#
#
# calculate(2, add=3, multiply=5)
#
# class Car:
#     def __init__(self, **kw):
#         self.make = kw.get("make")
#         self.model = kw.get("model")
#
#
# my_car = Car(make="nissan")
# print(my_car.model)
# print(my_car.make)

#BUTTONS, ENTRY AND SETTING COMPONENT OPTIONS
