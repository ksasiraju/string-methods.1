Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methonds
#len()
a="python"
str(len)=print(a)
SyntaxError: cannot assign to function call here. Maybe you meant '==' instead of '='?
len(a)
6
b="python course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1
#count
a="sasiraju son of ranga
SyntaxError: unterminated string literal (detected at line 1)
a="sasiraju so of ranga"
a.count("sasiraju")
1
a.count("ranga")
1
a.count("Of")
0
a.count("so")
1
a.count("s")
3
a.count("a")
4
a.count(a)
1
b="star"
b.count("a
        
SyntaxError: unterminated string literal (detected at line 1)
b.count("a")
        
1
#find a string
        
a="python"
        
a="python"
        
a[2]
        
't'
a.find("0")
        
-1
a.find("O")
        
-1
a.find("o")
        
4
b="hello"
        
b.find("1")
        
-1
b.find("l")
        
2
a[2:4]
        
'th'
b[2:4]
        
'll'
c="SASIRAJU"
        
c.find["R"]
        
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    c.find["R"]
TypeError: 'builtin_function_or_method' object is not subscriptable
c.find("R")
        
4
#escape sequences
        
#\n->new line
        
#\t->tab space
        
a="name\nmobileno\tmailid"
        
print(a)
        
name
mobileno	mailid
b="sasiraju\nmobileno:8885438599\tvijayawada:@ksasiraju6@gmail.com"
        
print(b)
        
sasiraju
mobileno:8885438599	vijayawada:@ksasiraju6@gmail.com
#replace()
        
a="wait untill u succeed"
        
a.replace("work","wait")
        
'wait untill u succeed'
a.replace("wait","work")
        
'work untill u succeed'
>>> a.replace("wait","work",2)
...         
'work untill u succeed'
>>> a="wait  wait wait untill u succeed"
...         
>>> .replace("wait","work",2)
...         
SyntaxError: invalid syntax
>>> a.replace("wait","work",2)
...         
'work  work wait untill u succeed'
>>> #strip()
...         
>>> #lstrip(),rstrip()
...         
>>> a=   "                     sasi             "
...         
>>> a.strip()
...         
'sasi'
>>> a.rstrip()
...         
'                     sasi'
>>> a.lstrip()
...         
'sasi             '\
