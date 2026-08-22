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