#!/usr/bin/env python3
# author:Alnk(李成果)

# 内置函数globals() locals()

name = 'tom'
age = 46


def func():
    sex = '男'
    hobby = '女'
    print(globals())  # 返回一个字典：全局作用域的所有内容
    # {..., 'name': 'tom', 'age': 46, ...} 两边还有其他的内容

    print(locals())   # 返回一个字典：当前位置的内容
    # {'hobby': '女', 'sex': '男'}

func()

print(globals())  # 返回一个字典：全局作用域的所有内容
# {..., 'name': 'tom', 'age': 46, ...} 两边还有其他的内容

print(locals())   # 返回一个字典：当前位置的内容
# {..., 'name': 'tom', 'age': 46, ...} 两边还有其他的内容
