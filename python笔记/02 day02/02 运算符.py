#!/usr/bin/env python3
# author:Alnk(李成果)

"""
运算符：
    算数运算，逻辑运算，赋值运算，比较运算，位运算，成员运算，身份运算...
    算数运算：+ - * /  **  //  %
    比较运算: == < > >= <=  !=
    赋值运算: = += -= *= /= ....
    逻辑运算: and or not
"""

# 一、逻辑运算: and or not
# 优先级：() > not > and > or ,同一优先级从左至右依次计算
# 1,运算符两边全部是比较运算
print(1 > 2 and 3 < 4 and 2 > 7 or 4 < 5)  # True
print(1 > 2 and 3 < 4 or 4 > 5 and 2 > 1 or 9 < 8)  # False

# 2,运算符两边全部是数值
# x or y: if x is True return x else y
print("-" * 20)
print(1 or 3)  # 1
print(2 or 3)  # 2
print(-1 or 3)  # -1
print(0 or 3)  # 3
print(1 or 3 or 0 or -1)  # 1

# x and y: 和上面相反 if x is True return y else x
print("-" * 20)
print(1 and 3)  # 3
print(2 and 3)  # 3
print(-1 and 3)  # 3
print(0 and 3)  # 0

# int ---> bool: 非0即True，0即False
# int ---> bool: True  1，False  0
print("-" * 20)
i = 0
print(bool(i))  # False
print(int(True))  # 1
print(int(False))  # 0

# 3,运算符两边即是比较又是数值
print("-" * 20)
print(1 > 2 or 3 and 4)  # 4


# 二、成员运算：in、not in
print("-" * 20)
s1 = "abcde"
s2 = 'ac'
print(s2 in s1)  # False

if s2 in s1:
    print(333)
else:
    print(111)  # 111
