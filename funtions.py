# positional arguments

from tracemalloc import Traceback


def multiply(a,b,c,d):
    return a*b*c*d

multiply(2,3,4,5)

# #PS E:\Python\python-practices> python -u "e:\Python\python-practices\funtions.py"
# Traceback (most recent call last):
#   File "e:\Python\python-practices\funtions.py", line 6, in <module>
#     multiply(2,3,4)
#     ~~~~~~~~^^^^^^^
# TypeError: multiply() missing 1 required positional argument: 'd'


# default arguments
def adition(a,b,d=12,c=5):
    return a+b+c+d

adition(2,3,5,5)


# PS E:\Python\python-practices> python -u "e:\Python\python-practices\funtions.py"
#   File "e:\Python\python-practices\funtions.py", line 20
#     def adition(a,b,d=12,c):
#                          ^
# SyntaxError: parameter without a default follows parameter witha default


# keyword arguments

def substraction(a,b,c,d):
    return a-b-c-d

substraction(b=5,c=3,d=2,a=10)                