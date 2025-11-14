Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
print("Hello, world!")

Hello, world!
x=19
print(x)
19
x
19
x="aryan"
print(x)
aryan
x=10
y=3
print(x=y)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    print(x=y)
TypeError: print() got an unexpected keyword argument 'x'
x=13
y=3
print(x+y)
16
x=float(7)
print(x)
7.0
x=str(4)
print(x)
4
x=str(4)
print(type(x))
<class 'str'>
print("to change the \n line")
to change the 
 line
print("first")print("second")
SyntaxError: invalid syntax
print(5%5)
0
print(6/3)
2.0
a=12
print("my age is " a year old)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("my age is " a, year old)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("my age is " a "year old")
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("my age is " ,a,"year old")
my age is  12 year old
_a=12;
x=y=z=12
print(z)
12
y="abcd"
print (a+b)
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    print (a+b)
NameError: name 'b' is not defined
x=12
y="abcd"
>>> y="abcd"
>>> print (a+b)
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    print (a+b)
NameError: name 'b' is not defined
>>> print(x,y)
12 abcd
>>> pint
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    pint
NameError: name 'pint' is not defined. Did you mean: 'print'?
>>> 

... 9
>>> print(a[2:5])
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    print(a[2:5])
TypeError: 'int' object is not subscriptable
>>> z='shalini
SyntaxError: unterminated string literal (detected at line 1)
>>> z="shalini"
>>> print(z[2:5])
ali
>>> print(z[-4;-2])
SyntaxError: invalid syntax
>>> print(z[-4:-2])
li
>>> z=abcde
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    z=abcde
NameError: name 'abcde' is not defined
>>> z="abcde"
>>> print(z.upper())
ABCDE
>>> z="abcd"
>>> g="nbjb"
>>> print(z"__"g)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> print(z+"__"g)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> print(z+"__"+g)
abcd__nbjb
