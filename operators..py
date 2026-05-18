Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a = 10
>>> b = 10
>>> print(a is b)
True
>>> b = 257
>>> a = 257
>>> print(a is b)
False
>>> print(b is a)
False
>>> a = 256
>>> b = 256
>>> print(a is b)
True
>>> b = 256
>>> a = 256
>>> print(a is b)
True
>>> a = 10
>>> b = 10
>>> print(id(a), id(b))
140736208131480 140736208131480
>>> print(a is b)
True
>>> a = 10
>>> b = 20
>>> print(id(a), id(b))
140736208131480 140736208131800
>>> 
>>> print(1 in [1,2,3,4])
True
>>> a = [1,2,3]
>>> b = [1,2,3]
>>> print(a is b)
False
>>> print(a == b)
True
>>> a = 20
>>> b = 10
>>> print(a is not b)
True
a = 20
b = 10
SyntaxError: multiple statements found while compiling a single statement
a = 20
b = 10
print(a >> b)
0
a = 256
b = 8
print(a >> b)
1
a = 95
b =
SyntaxError: invalid syntax
a = 95
b = 3
SyntaxError: multiple statements found while compiling a single statement
a = 95
b = 3
print(a >> b)
11
a = 100
b = 5
print(a << b)
3200
a = 95
b = 4
print(a << b)
1520
a = 10
b = 2
print(a << b)
40

============================================= RESTART: C:/Users/SHARAN/OneDrive/Desktop/Python/operators.py =============================================
30
subtraction of two numbers -10
multiplication of two numbers 200
